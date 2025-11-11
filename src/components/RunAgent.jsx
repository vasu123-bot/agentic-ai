import React, { useState } from "react";
import axios from "axios";
const API = "http://127.0.0.1:8000";

function RunAgent(){
  const [msg,setMsg]=useState("");
  const run=async()=>{
    try{
      const res = await axios.post(`${API}/run_agent`);
      setMsg(res.data.message);
    }catch(err){ setMsg("Error: "+(err.response?.data?.detail||err.message)); }
  };
  return (
    <div>
      <h2>Run Agent</h2>
      <p className="label">Click to run the LangGraph-like Agent (rules) — it will create alerts in the DB if rules match.</p>
      <button className="btn" onClick={run}>Run Agent Now</button>
      {msg && <div className="msg">{msg}</div>}
    </div>
  );
}
export default RunAgent;

