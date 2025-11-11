import React, { useState } from "react";
import axios from "axios";

const API = "http://127.0.0.1:8000";

function CreateParent() {
  const [form, setForm] = useState({
    name: "",
    email: "",
    password: "",
    student_id: "",
  });
  const [msg, setMsg] = useState("");

  const handle = (e) => setForm({ ...form, [e.target.name]: e.target.value });

  const submit = async () => {
    try {
      const payload = { ...form, student_id: Number(form.student_id) };
      const res = await axios.post(`${API}/create_parent`, payload);
      setMsg(res.data.message || "Parent created successfully!");
      setForm({ name: "", email: "", password: "", student_id: "" });
    } catch (err) {
      setMsg("❌ Error: " + (err.response?.data?.error || err.message));
    }
  };

  return (
    <div>
      <h2>Create Parent & Link Student</h2>
      <div className="label">Parent Name</div>
      <input
        name="name"
        className="input"
        value={form.name}
        onChange={handle}
      />
      <div className="label">Email</div>
      <input
        name="email"
        className="input"
        value={form.email}
        onChange={handle}
      />
      <div className="label">Password</div>
      <input
        type="password"
        name="password"
        className="input"
        value={form.password}
        onChange={handle}
      />
      <div className="label">Student ID to link</div>
      <input
        name="student_id"
        className="input"
        value={form.student_id}
        onChange={handle}
      />
      <button className="btn" onClick={submit}>
        Create Parent
      </button>
      {msg && <div className="msg">{msg}</div>}
    </div>
  );
}

export default CreateParent;
