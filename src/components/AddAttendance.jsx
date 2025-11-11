import React, { useState } from "react";
import axios from "axios";
const API = "http://127.0.0.1:8000";

export default function AddAttendance() {
  const [form, setForm] = useState({ student_id: "", course: "", attendance: "" });
  const [msg, setMsg] = useState("");
  const handleChange = (e) => setForm({ ...form, [e.target.name]: e.target.value });
  const submit = async () => {
    const res = await axios.post(`${API}/add_attendance`, form);
    setMsg(res.data.message);
  };

  return (
    <>
      <h3>Add Attendance</h3>
      <input name="student_id" placeholder="Student ID" onChange={handleChange} />
      <input name="course" placeholder="Course" onChange={handleChange} />
      <input name="attendance" placeholder="Attendance %" onChange={handleChange} />
      <button onClick={submit}>Add Attendance</button>
      <p className="message">{msg}</p>
    </>
  );
}
