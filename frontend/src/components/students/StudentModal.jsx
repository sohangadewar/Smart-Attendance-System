import { useState } from "react";
import StudentForm from "./StudentForm";

import {
  createStudent,
  updateStudent,
} from "../../services/studentService";

export default function StudentModal({
  title,
  onClose,
  onSuccess,
  editingStudent,
  isEditing,
}) {
  const [loading, setLoading] = useState(false);

  async function handleSubmit(student) {
    try {
      setLoading(true);

      if (isEditing) {
        await updateStudent(
          editingStudent.student_id,
          student
        );

        alert("✅ Student updated successfully!");
      } else {
        await createStudent(student);

        alert("✅ Student added successfully!");
      }

      onSuccess();
      onClose();

    } catch (error) {
      console.error(error);

      if (error.response) {
        alert(JSON.stringify(error.response.data));
      } else {
        alert(error.message);
      }

    } finally {
      setLoading(false);
    }
  }

  return (
    <div
      className="fixed inset-0 bg-black/50 flex justify-center items-center z-50"
      onClick={onClose}
    >
      <div
        className="bg-white rounded-2xl shadow-2xl w-full max-w-3xl p-8"
        onClick={(e) => e.stopPropagation()}
      >
        <div className="flex justify-between items-center mb-6">

          <h2 className="text-2xl font-bold">
            {isEditing ? "Edit Student" : "Add Student"}
          </h2>

          <button
            onClick={onClose}
            className="text-2xl hover:text-red-500"
          >
            ✕
          </button>

        </div>

        <StudentForm
          loading={loading}
          onSubmit={handleSubmit}
          initialData={editingStudent}
          isEditing={isEditing}
        />

      </div>
    </div>
  );
}