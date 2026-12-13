import axios from "axios";

const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || "/api",
  headers: {
    "Content-Type": "application/json",
  },
});

export async function fetchHealth() {
  const { data } = await api.get("/health/");
  return data;
}

export async function fetchDashboardInfo() {
  const { data } = await api.get("/dashboard/");
  return data;
}

export default api;
