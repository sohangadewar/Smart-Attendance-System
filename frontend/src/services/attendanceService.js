import API from "./api";

export async function markAttendance(studentId) {
  const response = await API.post(
    `/attendance/mark/${studentId}`
  );

  return response.data;
}



export async function getStudentCount() {
  const response = await API.get("/students");
  return response.data.length;
}