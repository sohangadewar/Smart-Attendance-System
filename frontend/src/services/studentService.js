import API from "./api";

export async function getStudents() {
  const response = await API.get("/students/");
  return response.data;
}

export async function createStudent(student) {
  const response = await API.post("/students/", student);
  return response.data;
}

export async function deleteStudent(studentId) {
  await API.delete(`/students/${studentId}`);
}

export async function updateStudent(studentId, data) {
  const response = await API.put(
    `/students/${studentId}`,
    data
  );

  return response.data;
}