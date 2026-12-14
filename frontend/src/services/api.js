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

export async function fetchBranches() {
  const { data } = await api.get("/branches/");
  return data;
}

export async function createBranch(payload) {
  const { data } = await api.post("/branches/", payload);
  return data;
}

export async function updateBranch(id, payload) {
  const { data } = await api.put(`/branches/${id}/`, payload);
  return data;
}

export async function deleteBranch(id) {
  await api.delete(`/branches/${id}/`);
}

export default api;

export async function fetchUsers() {
  const { data } = await api.get("/users/");
  return data;
}

export async function createUser(payload) {
  const { data } = await api.post("/users/", payload);
  return data;
}

export async function updateUser(id, payload) {
  const { data } = await api.patch(`/users/${id}/`, payload);
  return data;
}

export async function deleteUser(id) {
  await api.delete(/users//);
}
