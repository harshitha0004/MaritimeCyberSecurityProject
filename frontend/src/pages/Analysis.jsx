import React, { useEffect, useState } from "react";
import "../assets/theme.css";
import { Line } from "react-chartjs-2";
import "chart.js/auto";

function Analysis() {

  const [data, setData] = useState(null);

  useEffect(() => {
    fetch("http://127.0.0.1:5000/analysis")
      .then(res => res.json())
      .then(setData);
  }, []);

  if (!data) return <h2>Loading...</h2>;

  const latOriginal = data.original.map(p => p[0]);
  const latAttacked = data.attacked.map(p => p[0]);

  const labels = data.original.map((_, i) => i);

  const graphData = {
    labels,
    datasets: [
      {
        label: "Original Route",
        data: latOriginal,
        borderWidth: 2
      },
      {
        label: "Attacked Route",
        data: latAttacked,
        borderWidth: 2
      }
    ]
  };

  const anomalyData = {
    labels,
    datasets: [
      {
        label: "Anomaly Score",
        data: latOriginal.map((v, i) =>
          Math.abs(latAttacked[i] - v)
        ),
        borderWidth: 2
      }
    ]
  };

  return (
    
    <div className="analysis-container">

      {/* LEFT - LOGS */}
      <div className="logs-section">
        <div className="analysis-title">
          <h2>ANALYSIS</h2>
        </div>
        <h3>🚨 Logs</h3>

        <div className="logs-box">
          {data.logs.length === 0 ? (
            <p>No logs</p>
          ) : (
            data.logs.map((log, i) => (
              <p key={i}>{log}</p>
            ))
          )}
        </div>
      </div>

      {/* RIGHT - GRAPHS */}
          <div className="graphs-section">
            <h3> 📊Graphs</h3>

              <div className="graphs-scroll">

                  <div className="graph-card">
                      <h3>Route Comparison</h3>
                      <Line data={graphData} />
                  </div>

                  <div className="graph-card">
                      <h3>Anomaly Detection</h3>
                      <Line data={anomalyData} />
                  </div>

              </div>

          </div>

      {/* 🔥 FIXED SUMMARY */}
      <div className="summary-box">
        <h3>⚠ Risk Summary</h3>
        <p>
          GPS anomaly detected due to abnormal positional deviation.
          System identified irregular movement indicating spoofing attack.
        </p>
      </div>

    </div>
  );
}

export default Analysis;