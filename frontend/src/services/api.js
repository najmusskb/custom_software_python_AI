import axios from "axios";

const api = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || "/api",
});

export async function fetchHealth() {
  const { data } = await api.get("/health/");
  return data;
}

export async function fetchDashboardInfo() {
  const { data } = await api.get("/dashboard/");
  return data;
}

export async function fetchCompanyProfile() {
  const { data } = await api.get("/company-profile/");
  return data;
}

export async function saveCompanyProfile(formData) {
  const { data } = await api.put("/company-profile/", formData);
  return data;
}

export default api;
