import { useState } from "react";
import { startSession } from "../services/sessionService";

export default function StartAttendance() {
  const [form, setForm] = useState({
    teacher_id: "",
    subject: "",
    class_name: "",
    section: "",
    duration: 10,
  });

  function handleChange(e) {
    setForm({
      ...form,
      [e.target.name]: e.target.value,
    });
  }

  async function handleSubmit(e) {
    e.preventDefault();

    try {
      const session = await startSession(form);

      console.log(session);

      alert("Attendance session started successfully!");
    } catch (error) {
      console.error(error);

      alert(
        error.response?.data?.detail ||
          "Unable to start attendance session."
      );
    }
  }

  return (
    <div className="p-8">
      <h1 className="text-3xl font-bold">Start Attendance</h1>

      <p className="text-gray-500 mt-2">
        Create a new attendance session
      </p>

      <form
        onSubmit={handleSubmit}
        className="bg-white shadow-xl rounded-2xl p-8 mt-8 space-y-5 max-w-xl"
      >
        <input
          name="teacher_id"
          placeholder="Teacher ID"
          className="border rounded-lg p-3 w-full"
          value={form.teacher_id}
          onChange={handleChange}
          required
        />

        <input
          name="subject"
          placeholder="Subject"
          className="border rounded-lg p-3 w-full"
          value={form.subject}
          onChange={handleChange}
          required
        />

        <input
          name="class_name"
          placeholder="Class"
          className="border rounded-lg p-3 w-full"
          value={form.class_name}
          onChange={handleChange}
          required
        />

        <input
          name="section"
          placeholder="Section"
          className="border rounded-lg p-3 w-full"
          value={form.section}
          onChange={handleChange}
          required
        />

        <select
          name="duration"
          value={form.duration}
          onChange={handleChange}
          className="border rounded-lg p-3 w-full"
        >
          <option value={5}>5 Minutes</option>
          <option value={10}>10 Minutes</option>
          <option value={15}>15 Minutes</option>
          <option value={20}>20 Minutes</option>
        </select>

        <button
          type="submit"
          className="bg-blue-600 hover:bg-blue-700 text-white px-6 py-3 rounded-xl w-full"
        >
          Start Attendance
        </button>
      </form>
    </div>
  );
}