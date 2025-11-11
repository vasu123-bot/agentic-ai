import React, { useState } from "react";
import axios from "axios";

const API = "http://127.0.0.1:8000";

export default function CreateStudent() {
  const [form, setForm] = useState({ name: "", roll_no: "", year: "" });
  const [msg, setMsg] = useState("");

  const handleChange = (e) => setForm({ ...form, [e.target.name]: e.target.value });
  const submit = async () => {
    const res = await axios.post(`${API}/create_student`, form);
    setMsg(res.data.message);
  };

  return (
    <>
      <h3>Create Student</h3>
      <input name="name" placeholder="Name" onChange={handleChange} />
      <input name="roll_no" placeholder="Roll No" onChange={handleChange} />
      <input name="year" placeholder="Year" onChange={handleChange} />
      <button onClick={submit}>Add Student</button>
      <p className="message">{msg}</p>
    </>
  );
}
