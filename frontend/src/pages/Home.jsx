import React from "react";
import { useNavigate } from "react-router-dom";
import "../assets/theme.css";

function Home() {
  const navigate = useNavigate();

  return (
    <div className="center">
      <h1 className="neon-text">🚀 Ship Cyber Monitoring</h1>

      <button className="neon-btn" onClick={() => navigate("/admin")}>
        🛡️ Admin Panel
      </button>

      <button className="neon-btn" onClick={() => navigate("/hacker")}>
        🛑 Hacker Panel
      </button>
    </div>
  );
}

export default Home;