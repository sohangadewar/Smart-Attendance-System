import { FaEdit, FaTrash, FaCamera } from "react-icons/fa";

export default function StudentTable({
  students,
  onDelete,
  onEdit,
  onRegisterFace,
}) {
  return (
    <div className="bg-white rounded-xl shadow-lg overflow-hidden">
      <table className="w-full">
        <thead className="bg-slate-800 text-white">
          <tr>
            <th className="p-4 text-left">Roll No</th>
            <th className="p-4 text-left">Name</th>
            <th className="p-4 text-left">Class</th>
            <th className="p-4 text-left">Section</th>
            <th className="p-4 text-left">Face</th>
            <th className="p-4 text-center">Actions</th>
          </tr>
        </thead>

        <tbody>
          {students.map((student) => (
            <tr key={student.student_id} className="border-b hover:bg-slate-50">
              <td className="p-4">{student.student_id}</td>

              <td className="p-4 font-medium">{student.full_name}</td>

              <td className="p-4">{student.class_name}</td>

              <td className="p-4">{student.section}</td>

              <td className="p-4">
                {student.face_registered ? (
                  <span className="text-green-600 font-semibold">
                    Registered
                  </span>
                ) : (
                  <span className="text-red-600 font-semibold">
                    Not Registered
                  </span>
                )}
              </td>
              <td className="p-4">
                <div className="flex justify-center gap-3">
                  <button
                    onClick={() => onEdit(student)}
                    className="text-blue-600 hover:text-blue-800"
                    title="Edit Student"
                  >
                    <FaEdit />
                  </button>

                  <button
                    onClick={() => onRegisterFace(student.student_id)}
                    className="text-green-600 hover:text-green-800"
                    title="Register Face"
                  >
                    <FaCamera />
                  </button>

                  <button
                    onClick={() => onDelete(student.student_id)}
                    className="text-red-600 hover:text-red-800"
                    title="Delete Student"
                  >
                    <FaTrash />
                  </button>
                </div>
              </td>
            </tr>
          ))}

          {students.length === 0 && (
            <tr>
              <td colSpan="6" className="text-center p-8 text-gray-500">
                No students found.
              </td>
            </tr>
          )}
        </tbody>
      </table>
    </div>
  );
}
