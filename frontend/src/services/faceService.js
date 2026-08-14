  import API from "./api";

  export async function registerFace(studentId, image) {
    const response = await API.post("/face/register", {
      student_id: studentId,
      image: image,
    });

    return response.data;
  }

  export async function recognizeFace(image) {
    const response = await API.post("/face/recognize", {
      student_id: "",
      image: image,
    });

    return response.data;
  }