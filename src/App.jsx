import React, { useState } from "react";
import CreateStudent from "./components/CreateStudent";
import CreateParent from "./components/CreateParent";
import AddGrade from "./components/AddGrade";
import AddAttendance from "./components/AddAttendance";
import AddEngagement from "./components/AddEngagement";
import Dashboard from "./components/Dashboard";
import RunAgent from "./components/RunAgent";

export default function App() {
  const [tab, setTab] = useState("student");

  return (
    <div className="container">
      <h2>🎓 Real-time Student Progress & Engagement Tracker</h2>
      <div className="tabs">
        {["student","parent","grade","attendance","engagement","dashboard","agent"].map(t => (
          <button key={t} onClick={() => setTab(t)}>{t.toUpperCase()}</button>
        ))}
      </div>

      {tab === "student" && <CreateStudent />}
      {tab === "parent" && <CreateParent />}
      {tab === "grade" && <AddGrade />}
      {tab === "attendance" && <AddAttendance />}
      {tab === "engagement" && <AddEngagement />}
      {tab === "dashboard" && <Dashboard />}
      {tab === "agent" && <RunAgent />}
    </div>
  );
}
