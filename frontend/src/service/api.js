import axios from "axios";

const API = "http://127.0.0.1:8000";

export const getSensors = async () => {
  const res = await axios.get(`${API}/sensor/data`);
  return res.data;
};

export const toggleFan = async (state) => {
  await axios.post(`${API}/device/fan?status=${state ? "ON" : "OFF"}`);
};

export const toggleLight = async (state) => {
  await axios.post(`${API}/device/bulb?status=${state ? "ON" : "OFF"}`);
};

export const setMode = async (state) => {
  await axios.post(`${API}/mode?status=${state ? "AUTO" : "MANUAL"}`)
}