// src/components/Dashboard.jsx
import React, { useState } from "react";
import axios from "axios";

const API = "http://127.0.0.1:8000";

function Dashboard() {
  const [form, setForm] = useState({ email: "", password: "" });
  const [data, setData] = useState(null);
  const [msg, setMsg] = useState("");

  const handle = (e) => setForm({ ...form, [e.target.name]: e.target.value });

  const login = async () => {
    try {
      const res = await axios.post(`${API}/login`, form);
      if (res.data.error) {
        setMsg(res.data.error);
        setData(null);
        return;
      }

      const parent_id = res.data.parent_id;
      const dash = await axios.get(`${API}/parents/${parent_id}/dashboard`);
      setData(dash.data);
      setMsg("");
    } catch (err) {
      setMsg("Error: " + (err.response?.data?.detail || err.message));
    }
  };

  return (
    <div>
      <h2>Parent Dashboard</h2>
      <div className="label">Parent Email</div>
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
      <button className="btn" onClick={login}>
        Login & Load Dashboard
      </button>

      {msg && <div className="msg">{msg}</div>}

      {data && (
        <>
          <div style={{ marginTop: 16 }} className="small-card">
            <h3>
              {data.student.name} ({data.student.roll_no})
            </h3>
            <p>
              GPA: {data.metrics.gpa} • Attendance: {data.metrics.attendance}% •
              Engagement: {data.metrics.engagement}
            </p>
          </div>

          <h4 style={{ marginTop: 12 }}>Grades</h4>
          <pre>{JSON.stringify(data.grades, null, 2)}</pre>

          <h4>Attendance</h4>
          <pre>{JSON.stringify(data.attendance, null, 2)}</pre>

          <h4>Engagement</h4>
          <pre>{JSON.stringify(data.engagement, null, 2)}</pre>

          <h4>Alerts</h4>
          <pre>{JSON.stringify(data.alerts, null, 2)}</pre>
        </>
      )}
    </div>
  );
}

export default Dashboard;
