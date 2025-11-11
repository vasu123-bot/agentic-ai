from .database import SessionLocal
from .models import Attendance, Alert
import datetime

def agent_check_student_status():
    db = SessionLocal()
    records = db.query(Attendance).all()
    for rec in records:
        if rec.attendance_percent < 75:
            alert = Alert(
                student_id=rec.student_id,
                type="attendance",
                message=f"⚠ Attendance dropped to {rec.attendance_percent}%",
                created_at=str(datetime.datetime.now())
            )
            db.add(alert)
    db.commit()
    db.close()
    return {"status": "Agent checked and updated alerts."}
