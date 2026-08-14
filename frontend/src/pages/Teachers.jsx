import { useEffect, useState } from "react";
import axios from "axios";

export default function Teachers() {
  const [teachers, setTeachers] = useState([]);

  useEffect(() => {
    loadTeachers();
  }, []);

  async function loadTeachers() {
    try {
      const res = await axios.get("http://127.0.0.1:8000/teachers");
      setTeachers(res.data);
    } catch (err) {
      console.error(err);
    }
  }

  return (
    <div className="p-8">
      <h1 className="text-3xl font-bold mb-6">Teachers</h1>

      <div className="bg-white rounded-xl shadow-lg overflow-hidden">
        <table className="w-full">
          <thead className="bg-blue-600 text-white">
            <tr>
              <th className="p-3">Teacher ID</th>
              <th className="p-3">Name</th>
              <th className="p-3">Department</th>
              <th className="p-3">Email</th>
              <th className="p-3">Phone</th>
            </tr>
          </thead>

          <tbody>
            {teachers.map((teacher) => (
              <tr key={teacher.teacher_id} className="border-b">
                <td className="p-3">{teacher.teacher_id}</td>
                <td className="p-3">{teacher.full_name}</td>
                <td className="p-3">{teacher.department}</td>
                <td className="p-3">{teacher.email}</td>
                <td className="p-3">{teacher.phone}</td>
              </tr>
            ))}
          </tbody>
        </table>
      </div>
    </div>
  );
}