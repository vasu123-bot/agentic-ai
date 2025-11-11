# backend/main.py
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
import sqlite3, datetime
from pydantic import BaseModel
from typing import List, Dict

app = FastAPI(title="Agentic Student Progress API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

DB = "database.db"
conn = sqlite3.connect(DB, check_same_thread=False)
cur = conn.cursor()

# create tables
cur.executescript("""
CREATE TABLE IF NOT EXISTS students (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT,
  roll_no TEXT,
  year TEXT
);
CREATE TABLE IF NOT EXISTS parents (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  name TEXT,
  email TEXT UNIQUE,
  password TEXT
);
CREATE TABLE IF NOT EXISTS student_parent (
  student_id INTEGER,
  parent_id INTEGER
);
CREATE TABLE IF NOT EXISTS grades (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  student_id INTEGER,
  course TEXT,
  grade REAL,
  semester TEXT
);
CREATE TABLE IF NOT EXISTS attendance (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  student_id INTEGER,
  course TEXT,
  attendance_percent REAL
);
CREATE TABLE IF NOT EXISTS engagement (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  student_id INTEGER,
  activity TEXT,
  score REAL,
  timestamp TEXT
);
CREATE TABLE IF NOT EXISTS alerts (
  id INTEGER PRIMARY KEY AUTOINCREMENT,
  student_id INTEGER,
  type TEXT,
  message TEXT,
  created_at TEXT
);
""")
conn.commit()

# seed demo data if not exist
def seed_demo():
    cur.execute("SELECT COUNT(*) FROM students")
    if cur.fetchone()[0] == 0:
        cur.execute("INSERT INTO students (id,name,roll_no,year) VALUES (1,'Alice Johnson','CSE101','3rd Year')")
        cur.execute("INSERT INTO parents (id,name,email,password) VALUES (1,'Parent Johnson','parent1@example.com','1234')")
        cur.execute("INSERT INTO student_parent VALUES (1,1)")
        # grades
        cur.execute("INSERT INTO grades (student_id,course,grade,semester) VALUES (1,'AI',8.2,'Sem5')")
        cur.execute("INSERT INTO grades (student_id,course,grade,semester) VALUES (1,'ML',7.5,'Sem5')")
        # attendance
        cur.execute("INSERT INTO attendance (student_id,course,attendance_percent) VALUES (1,'AI',72)")
        cur.execute("INSERT INTO attendance (student_id,course,attendance_percent) VALUES (1,'ML',90)")
        # engagement
        cur.execute("INSERT INTO engagement (student_id,activity,score,timestamp) VALUES (1,'Forum Post',0.6,'2025-09-10')")
        cur.execute("INSERT INTO engagement (student_id,activity,score,timestamp) VALUES (1,'Assignment',0.8,'2025-09-12')")
        conn.commit()

seed_demo()

# Pydantic models
class StudentIn(BaseModel):
    name: str
    roll_no: str
    year: str

class ParentIn(BaseModel):
    name: str
    email: str
    password: str
    student_id: int

class GradeIn(BaseModel):
    student_id: int
    course: str
    grade: float
    semester: str

class AttendanceIn(BaseModel):
    student_id: int
    course: str
    attendance: float

class EngagementIn(BaseModel):
    student_id: int
    activity: str
    score: float
    timestamp: str

class LoginIn(BaseModel):
    email: str
    password: str

# endpoints
@app.post("/create_student")
def create_student(data: StudentIn):
    cur.execute("INSERT INTO students (name,roll_no,year) VALUES (?,?,?)", (data.name, data.roll_no, data.year))
    conn.commit()
    return {"message": f"Student '{data.name}' created", "student_id": cur.lastrowid}

@app.post("/create_parent")
def create_parent(data: ParentIn):
    # Validate student exists
    cur.execute("SELECT id FROM students WHERE id=?", (data.student_id,))
    if not cur.fetchone():
        raise HTTPException(status_code=400, detail="Invalid student_id")
    try:
        cur.execute("INSERT INTO parents (name,email,password) VALUES (?,?,?)", (data.name, data.email, data.password))
        pid = cur.lastrowid
        cur.execute("INSERT INTO student_parent (student_id,parent_id) VALUES (?,?)", (data.student_id, pid))
        conn.commit()
        return {"message": f"Parent '{data.name}' created and linked to student {data.student_id}", "parent_id": pid}
    except sqlite3.IntegrityError:
        raise HTTPException(status_code=400, detail="Email already used")

@app.post("/add_grade")
def add_grade(data: GradeIn):
    cur.execute("INSERT INTO grades (student_id,course,grade,semester) VALUES (?,?,?,?)",
                (data.student_id, data.course, data.grade, data.semester))
    conn.commit()
    return {"message": "Grade added"}

@app.post("/add_attendance")
def add_attendance(data: AttendanceIn):
    cur.execute("INSERT INTO attendance (student_id,course,attendance_percent) VALUES (?,?,?)",
                (data.student_id, data.course, data.attendance))
    conn.commit()
    return {"message": "Attendance added"}

@app.post("/add_engagement")
def add_engagement(data: EngagementIn):
    cur.execute("INSERT INTO engagement (student_id,activity,score,timestamp) VALUES (?,?,?,?)",
                (data.student_id, data.activity, data.score, data.timestamp))
    conn.commit()
    return {"message": "Engagement added"}

@app.post("/login")
def login(data: LoginIn):
    cur.execute("SELECT id FROM parents WHERE email=? AND password=?", (data.email, data.password))
    row = cur.fetchone()
    if not row:
        return {"error": "Invalid login"}
    parent_id = row[0]
    # find first linked student
    cur.execute("SELECT student_id FROM student_parent WHERE parent_id=?", (parent_id,))
    s = cur.fetchone()
    if not s:
        return {"error": "No student linked"}
    student_id = s[0]
    cur.execute("SELECT id,name,roll_no,year FROM students WHERE id=?", (student_id,))
    st = cur.fetchone()
    return {"parent_id": parent_id, "student": {"id": st[0], "name": st[1], "roll_no": st[2], "year": st[3]}}

@app.get("/parents/{parent_id}/dashboard")
def parent_dashboard(parent_id: int):
    # get student id
    cur.execute("SELECT student_id FROM student_parent WHERE parent_id=?", (parent_id,))
    s = cur.fetchone()
    if not s:
        raise HTTPException(status_code=404, detail="No student linked")
    student_id = s[0]
    # fetch student
    cur.execute("SELECT id,name,roll_no,year FROM students WHERE id=?", (student_id,))
    st = cur.fetchone()
    # grades, attendance, engagement, alerts
    grades = [dict(zip(["id","student_id","course","grade","semester"], r)) for r in cur.execute("SELECT id,student_id,course,grade,semester FROM grades WHERE student_id=?", (student_id,)).fetchall()]
    attendance = [dict(zip(["id","student_id","course","attendance_percent"], r)) for r in cur.execute("SELECT id,student_id,course,attendance_percent FROM attendance WHERE student_id=?", (student_id,)).fetchall()]
    engagement = [dict(zip(["id","student_id","activity","score","timestamp"], r)) for r in cur.execute("SELECT id,student_id,activity,score,timestamp FROM engagement WHERE student_id=?", (student_id,)).fetchall()]
    alerts = [dict(zip(["id","student_id","type","message","created_at"], r)) for r in cur.execute("SELECT id,student_id,type,message,created_at FROM alerts WHERE student_id=? ORDER BY id DESC", (student_id,)).fetchall()]

    # compute metrics
    gpa = round(sum([g["grade"] for g in grades]) / len(grades), 2) if grades else 0.0
    att_avg = round(sum([a["attendance_percent"] for a in attendance]) / len(attendance), 1) if attendance else 0.0
    eng_avg = round(sum([e["score"] for e in engagement]) / len(engagement), 2) if engagement else 0.0

    return {
        "student": {"id": st[0], "name": st[1], "roll_no": st[2], "year": st[3]},
        "metrics": {"gpa": gpa, "attendance": att_avg, "engagement": eng_avg},
        "grades": grades,
        "attendance": attendance,
        "engagement": engagement,
        "alerts": alerts
    }

@app.post("/run_agent")
def run_agent():
    # simple agentic rules: attendance < 75 -> alert, gpa<6 -> alert, engagement < 0.4 -> alert
    # attendance alerts
    cur.execute("SELECT student_id, attendance_percent FROM attendance")
    for sid, att in cur.fetchall():
        if att < 75:
            cur.execute("INSERT INTO alerts (student_id,type,message,created_at) VALUES (?,?,?,?)",
                        (sid, "attendance", f"⚠ Attendance dropped to {att}%", str(datetime.datetime.now())))
    # gpa check per student
    cur.execute("SELECT DISTINCT student_id FROM grades")
    for (sid,) in cur.fetchall():
        rows = cur.execute("SELECT grade FROM grades WHERE student_id=?", (sid,)).fetchall()
        grades = [r[0] for r in rows]
        if grades:
            gpa = sum(grades)/len(grades)
            if gpa < 6.0:
                cur.execute("INSERT INTO alerts (student_id,type,message,created_at) VALUES (?,?,?,?)",
                            (sid, "gpa", f"⚠ GPA low: {round(gpa,2)}", str(datetime.datetime.now())))
    # engagement check per student
    cur.execute("SELECT DISTINCT student_id FROM engagement")
    for (sid,) in cur.fetchall():
        rows = cur.execute("SELECT score FROM engagement WHERE student_id=?", (sid,)).fetchall()
        scores = [r[0] for r in rows]
        if scores:
            avg = sum(scores)/len(scores)
            if avg < 0.4:
                cur.execute("INSERT INTO alerts (student_id,type,message,created_at) VALUES (?,?,?,?)",
                            (sid, "engagement", f"⚠ Engagement low: {round(avg,2)}", str(datetime.datetime.now())))
    conn.commit()
    return {"message": "Agent run complete. Alerts created (if any)."}

@app.get("/get_students")
def get_students():
    rows = cur.execute("SELECT id,name,roll_no,year FROM students").fetchall()
    data = [{"id":r[0],"name":r[1],"roll_no":r[2],"year":r[3]} for r in rows]
    return {"students": data}
