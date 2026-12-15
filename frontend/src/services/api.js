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

export async function fetchNameEntries(resource, branchId) {
  const params = branchId ? { branch: branchId } : {};
  const { data } = await api.get(`/${resource}/`, { params });
  return data;
}

export async function createNameEntry(resource, payload) {
  const { data } = await api.post(`/${resource}/`, payload);
  return data;
}

export async function updateNameEntry(resource, id, payload) {
  const { data } = await api.put(`/${resource}/${id}/`, payload);
  return data;
}

export async function deleteNameEntry(resource, id) {
  await api.delete(`/${resource}/${id}/`);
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
  await api.delete(`/users/${id}/`);
}

export async function login(payload) {
  const { data } = await api.post("/login/", payload);
  return data;
}

export async function fetchParties(resource, branchId) {
  const params = branchId ? { branch: branchId } : {};
  const { data } = await api.get(`/${resource}/`, { params });
  return data;
}

export async function fetchPartyNextCode(resource, branchId) {
  const { data } = await api.get(`/${resource}/next-code/`, {
    params: branchId ? { branch: branchId } : {},
  });
  return data.code;
}

export async function createParty(resource, payload) {
  const { data } = await api.post(`/${resource}/`, payload);
  return data;
}

export async function updateParty(resource, id, payload) {
  const { data } = await api.put(`/${resource}/${id}/`, payload);
  return data;
}

export async function deleteParty(resource, id) {
  await api.delete(`/${resource}/${id}/`);
}

export async function fetchProducts(params) {
  const { data } = await api.get("/products/", { params });
  return data;
}

export async function fetchProductNextCode(branchId) {
  const { data } = await api.get("/products/next-code/", {
    params: branchId ? { branch: branchId } : {},
  });
  return data.code;
}

export async function createProduct(payload) {
  const { data } = await api.post("/products/", payload);
  return data;
}

export async function updateProduct(id, payload) {
  const { data } = await api.put(`/products/${id}/`, payload);
  return data;
}

export async function deleteProduct(id) {
  await api.delete(`/products/${id}/`);
}
