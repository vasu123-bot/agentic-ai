import React, { useState } from "react";
import axios from "axios";
const API = "http://127.0.0.1:8000";

export default function AddEngagement() {
  const [form, setForm] = useState({ student_id: "", activity: "", score: "", timestamp: "" });
  const [msg, setMsg] = useState("");
  const handleChange = (e) => setForm({ ...form, [e.target.name]: e.target.value });
  const submit = async () => {
    const res = await axios.post(`${API}/add_engagement`, form);
    setMsg(res.data.message);
  };

  return (
    <>
      <h3>Add Engagement</h3>
      <input name="student_id" placeholder="Student ID" onChange={handleChange} />
      <input name="activity" placeholder="Activity (Quiz, Forum...)" onChange={handleChange} />
      <input name="score" placeholder="Score (0-1)" onChange={handleChange} />
      <input name="timestamp" placeholder="Date (YYYY-MM-DD)" onChange={handleChange} />
      <button onClick={submit}>Add Engagement</button>
      <p className="message">{msg}</p>
    </>
  );
}
