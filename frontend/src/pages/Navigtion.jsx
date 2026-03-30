import React, { useEffect, useState } from "react";
import {
  MapContainer,
  TileLayer,
  Marker,
  Polyline,
  CircleMarker
} from "react-leaflet";
import { useLocation, useNavigate } from "react-router-dom";
import "leaflet/dist/leaflet.css";
import "../assets/theme.css";

function Navigation() {
  const location = useLocation();
  const navigate = useNavigate();

  const ship_id = location.state?.ship_id;
  const ship_name = location.state?.ship_name;

  const [route, setRoute] = useState([]);
  const [ended, setEnded] = useState(false);
  const [alert, setAlert] = useState(null);
  const [anomalies, setAnomalies] = useState([]);
  const [risk, setRisk] = useState(0);
  useEffect(() => {
    fetch("http://127.0.0.1:5000/start", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ ship_id })
    });
  }, [ship_id]);

  useEffect(() => {
    const interval = setInterval(async () => {
      const res = await fetch("http://127.0.0.1:5000/next");
      const data = await res.json();

      if (data.end) {
        setEnded(true);
        return;
      }
      setRoute(prev => [
        ...prev,
        [data.lat, data.lon, data.sog, data.cog]
      ]);
      if (data.alert) {
        setAlert(data.alert);

        setAnomalies(prev => [
          ...prev,
          [data.lat, data.lon]
        ]);

        setRisk(prev => Math.min(prev + 20, 100));
      } else {
        setAlert(null);
        setRisk(prev => Math.max(prev - 5, 0));
      }

    }, 1000);

    return () => clearInterval(interval);
  }, []);

  const current = route[route.length - 1];

  return (
    <div>
      <div className="top-bar">

        <div>
          <h2>🚢 {ship_name}</h2>
          <p className="mmsi-text">MMSI: {ship_id}</p>
        </div>

        <div className="top-center">
          <h1>NAVIGATION CONTROL</h1>
        </div>

        <div></div>

      </div>

      <div className="nav-container">

        <div className="map-section">
          {route.length > 0 && route[0] && (
            <MapContainer
              center={[route[0][0], route[0][1]]}
              zoom={14}
              className="map"
            >
              <TileLayer url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png" />

              {/* route */}
              <Polyline
                positions={route.map(p => [p[0], p[1]])}
                color="blue"
              />

              {/* current position */}
              {current && (
                <Marker position={[current[0], current[1]]} />
              )}

              {/* 🔴 anomaly points */}
              {anomalies.map((pos, i) => (
                <CircleMarker
                  key={i}
                  center={pos}
                  radius={6}
                  pathOptions={{ color: "red" }}
                />
              ))}

            </MapContainer>
          )}
        </div>

        <div className="dashboard-section">

          <div className="param-grid">

            <div className="card">
              <p>LATITUDE</p>
              <h2>{current ? current[0].toFixed(5) : "-"}</h2>
            </div>

            <div className="card">
              <p>LONGITUDE</p>
              <h2>{current ? current[1].toFixed(5) : "-"}</h2>
            </div>

            <div className="card">
              <p>SPEED</p>
              <h2>{current ? current[2].toFixed(2) : "-"}</h2>
            </div>

            <div className="card">
              <p>HEADING</p>
              <h2>{current ? current[3].toFixed(0) : "-"}</h2>
            </div>

          </div>

          {/* 🚨 ALERT */}
          {alert && (
            <div className="alert-box">
              {alert}
            </div>
          )}

          <div className="risk-box">
            <p>RISK LEVEL</p>
            <div className="risk-bar">
              <div
                className="risk-fill"
                style={{ width: `${risk}%` }}
              ></div>
            </div>
          </div>

          {/* END */}
          {ended && (
            <>
              <h2 style={{ color: "red", marginTop: "20px" }}>
                Navigation Ended
              </h2>

              <button
                className="start-btn"
                onClick={() => navigate("/analysis")}
              >
                View Analysis
              </button>
            </>
          )}

        </div>

      </div>

    </div>
  );
}

export default Navigation;