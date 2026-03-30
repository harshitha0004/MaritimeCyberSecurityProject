import React, { useEffect, useState } from "react";
import { MapContainer, TileLayer, Marker, Polyline } from "react-leaflet";
import "leaflet/dist/leaflet.css";
import "../assets/theme.css";

function Hacker() {

  const [route, setRoute] = useState([]);
  const [shipId, setShipId] = useState(null);
  const [active, setActive] = useState(false);
  const [status, setStatus] = useState("");

  useEffect(() => {
    fetch("http://127.0.0.1:5000/state")
      .then(res => res.json())
      .then(data => {
        if (data.active) {
          setActive(true);
          setShipId(data.ship_id);
          setRoute(data.route);
        }
      });
  }, []);

  useEffect(() => {
    if (!active) return;

    const interval = setInterval(async () => {
      const res = await fetch("http://127.0.0.1:5000/next");
      const data = await res.json();

      if (!data.end) {
        setRoute(prev => [...prev, [data.lat, data.lon]]);
      }
    }, 1000);

    return () => clearInterval(interval);
  }, [active]);

  const inject = async (type) => {
    await fetch("http://127.0.0.1:5000/inject", {
      method: "POST",
      headers: {
        "Content-Type": "application/json"
      },
      body: JSON.stringify({ attack: type })
    });

    setStatus(type.toUpperCase() + " attack started");
  };

  const stopAttack = async () => {
    await fetch("http://127.0.0.1:5000/end_attack", {
      method: "POST"
    });

    setStatus("Attack stopped");
  };

  const current = route[route.length - 1];

  return (
    <div>
      <div className="top-bar">

        <div className="top-left">
          <h2>🛑 HACKER CONTROL</h2>
          <p className="mmsi-text">
            {active ? `Target MMSI: ${shipId}` : "No Active Ship"}
          </p>
        </div>

        <div className="top-center">
          <h1>ATTACK CONTROL PANEL</h1>
        </div>

        <div className="top-right"></div>

      </div>

      {!active && (
        <div style={{ textAlign: "center", marginTop: "100px" }}>
          <h2 style={{ color: "red" }}>⚠ No Active Navigation</h2>
        </div>
      )}

      {active && (
        <div className="nav-container">

          <div className="map-section">
            {route.length > 0 && route[0] && (
              <MapContainer
                center={[route[0][0], route[0][1]]}
                zoom={14}
                className="map"
              >
                <TileLayer url="https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png" />

                <Polyline
                  positions={route.map(p => [p[0], p[1]])}
                  color="red"
                />

                {current && (
                  <Marker position={[current[0], current[1]]} />
                )}
              </MapContainer>
            )}
          </div>

          <div className="dashboard-section">

            <div className="param-grid">

              <button className="attack-card" onClick={() => inject("jump")}>
                <p>ATTACK</p>
                <h2>JUMP</h2>
              </button>

              <button className="attack-card" onClick={() => inject("drift")}>
                <p>ATTACK</p>
                <h2>DRIFT</h2>
              </button>

              <button className="attack-card" onClick={() => inject("dos")}>
                <p>ATTACK</p>
                <h2>DoS</h2>
              </button>

              <button className="attack-card" onClick={() => inject("replay")}>
                <p>ATTACK</p>
                <h2>REPLAY</h2>
              </button>
              <button className="attack-card" onClick={stopAttack}>
                <p>CONTROL</p>
                <h2>END</h2>
              </button>

            </div>

            {/* STATUS */}
            <div className="alert-panel">
              <p>{status}</p>
            </div>

          </div>

        </div>
      )}

    </div>
  );
}

export default Hacker;