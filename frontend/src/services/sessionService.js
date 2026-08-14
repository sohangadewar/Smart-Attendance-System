import API from "./api";

export async function startSession(data) {
  const response = await API.post("/sessions/start", data);
  return response.data;
}

export async function getActiveSession() {
  const response = await API.get("/sessions/active");
  return response.data;
}

export async function closeSession(sessionId) {
  const response = await API.post(`/sessions/close/${sessionId}`);
  return response.data;
}