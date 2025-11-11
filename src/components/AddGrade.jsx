import React, { useState } from "react";
import axios from "axios";
const API = "http://127.0.0.1:8000";

export default function AddGrade() {
  const [form, setForm] = useState({ student_id: "", course: "", grade: "", semester: "" });
  const [msg, setMsg] = useState("");
  const handleChange = (e) => setForm({ ...form, [e.target.name]: e.target.value });
  const submit = async () => {
    const res = await axios.post(`${API}/add_grade`, form);
    setMsg(res.data.message);
  };

  return (
    <>
      <h3>Add Grades</h3>
      <input name="student_id" placeholder="Student ID" onChange={handleChange} />
      <input name="course" placeholder="Course" onChange={handleChange} />
      <input name="grade" placeholder="Grade" onChange={handleChange} />
      <input name="semester" placeholder="Semester" onChange={handleChange} />
      <button onClick={submit}>Add Grade</button>
      <p className="message">{msg}</p>
    </>
  );
}
