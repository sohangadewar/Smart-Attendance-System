import { useState } from "react";

export default function TeacherDashboard() {
  const [attendanceStarted, setAttendanceStarted] = useState(false);

  const teacher = {
    name: "A. Mounika",
    staffCode: "MRDU2502T092",
    department: "CSE-DS",
  };

  const currentClass = {
    subject: "Object Oriented Programming Through Java",
    className: "III CSE-DS",
    section: "A",
    room: "302",
    period: "P1",
    time: "09:15 AM - 10:10 AM",
  };

  function handleAttendance() {
    setAttendanceStarted(!attendanceStarted);
  }

  return (
    <div className="p-8 bg-slate-100 min-h-screen">
      <h1 className="text-3xl font-bold">Teacher Dashboard</h1>

      <p className="text-gray-500 mt-2">Welcome back, {teacher.name}</p>

      {/* Teacher Card */}

      <div className="bg-white rounded-2xl shadow-lg p-6 mt-8">
        <h2 className="text-xl font-bold mb-4">Teacher Information</h2>

        <p>
          <strong>Name:</strong> {teacher.name}
        </p>

        <p>
          <strong>Staff Code:</strong> {teacher.staffCode}
        </p>

        <p>
          <strong>Department:</strong> {teacher.department}
        </p>
      </div>

      {/* Current Class */}

      <div className="bg-white rounded-2xl shadow-lg p-6 mt-8">
        <h2 className="text-xl font-bold mb-4">Current Class</h2>

        <p>
          <strong>Subject:</strong> {currentClass.subject}
        </p>

        <p>
          <strong>Class:</strong> {currentClass.className}
        </p>

        <p>
          <strong>Section:</strong> {currentClass.section}
        </p>

        <p>
          <strong>Room:</strong> {currentClass.room}
        </p>

        <p>
          <strong>Period:</strong> {currentClass.period}
        </p>

        <p>
          <strong>Time:</strong> {currentClass.time}
        </p>
      </div>

      {/* Attendance */}

      <div className="bg-white rounded-2xl shadow-lg p-6 mt-8">
        {!attendanceStarted ? (
          <button
            onClick={handleAttendance}
            className="bg-green-600 hover:bg-green-700 text-white px-8 py-3 rounded-xl"
          >
            Start Attendance
          </button>
        ) : (
          <div>
            <h2 className="text-2xl font-bold text-green-600">
              Attendance Running
            </h2>

            <h3 className="text-5xl font-bold mt-6">482931</h3>

            <p className="text-gray-500 mt-2">Attendance Code</p>

            <div className="mt-8 flex gap-10">
              <div>
                <h3 className="text-3xl font-bold">41</h3>

                <p>Present</p>
              </div>

              <div>
                <h3 className="text-3xl font-bold">7</h3>

                <p>Absent</p>
              </div>
            </div>

            <button
              onClick={handleAttendance}
              className="mt-8 bg-red-600 hover:bg-red-700 text-white px-8 py-3 rounded-xl"
            >
              Close Attendance
            </button>
          </div>
        )}
      </div>
    </div>
  );
}
