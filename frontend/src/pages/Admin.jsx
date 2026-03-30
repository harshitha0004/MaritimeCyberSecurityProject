import React, { useEffect, useState } from "react";
import { getShips } from "../services/api";
import "../assets/theme.css";
import { useNavigate } from "react-router-dom";

function Admin() {
  const [ships, setShips] = useState({});
  const [selectedMMSI, setSelectedMMSI] = useState(null);

  const navigate = useNavigate();

  useEffect(() => {
    const fetchShips = async () => {
      const res = await getShips();
      setShips(res.data);
    };
    fetchShips();
  }, []);

  const startNavigation = () => {
    navigate("/navigation", {
      state: {
        ship_id: selectedMMSI,
        ship_name: ships[selectedMMSI]
      }
    });
  };

  return (
    <div className="center">
      <h1 className="neon-text">🛰️ CONTROL ROOM</h1>

      {/* SHIPS */}
      <div className="section">
        <h3>🚢 Select Ship</h3>

        <div className="row">
          {Object.entries(ships).map(([mmsi, name]) => (
            <button
              key={mmsi}
              className={`btn ${selectedMMSI === mmsi ? "active" : ""}`}
              onClick={() => setSelectedMMSI(mmsi)}
            >
              {name}
            </button>
          ))}
        </div>
      </div>

      {/* START BUTTON */}
      {selectedMMSI && (
        <button className="start-btn" onClick={startNavigation}>
          ▶ Start Navigation
        </button>
      )}
    </div>
  );
}

export default Admin;