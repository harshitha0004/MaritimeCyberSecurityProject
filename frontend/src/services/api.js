import axios from "axios";

// 🔹 Create axios instance
const API = axios.create({
  baseURL: "http://127.0.0.1:5000"
});

// 🔹 Get ships (MMSI + sessions/dates)
export const getShips = async () => {
  try {
    const res = await API.get("/ships");
    return res;
  } catch (error) {
    console.error("Error fetching ships:", error);
  }
};

// 🔹 Start simulation (attack + ML)
export const simulateAttack = async (data) => {
  try {
    const res = await API.post("/simulate", data);
    return res;
  } catch (error) {
    console.error("Error in simulation:", error);
  }
};
export const getSimulation = async (data) => {
  try {
    const res = await API.post("/simulate", data);
    return res.data;
  } catch (err) {
    console.error("Simulation error:", err);
  }
};
