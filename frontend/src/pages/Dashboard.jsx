import { useEffect, useState } from "react";
import API from "../services/api";
import {
  FaUserGraduate,
  FaChalkboardTeacher,
  FaCheckCircle,
  FaTimesCircle,
} from "react-icons/fa";
import AttendanceChart from "../components/dashboard/AttendanceChart";
import RecentAttendance from "../components/dashboard/RecentAttendance";

export default function Dashboard() {
  const [stats, setStats] = useState({
    students: 0,
    teachers: 0,
    present: 0,
    absent: 0,
  });
  const [time, setTime] = useState(new Date());

  useEffect(() => {
    loadStats();
  }, []);
  useEffect(() => {
    const timer = setInterval(() => {
      setTime(new Date());
    }, 1000);

    return () => clearInterval(timer);
  }, []);

  async function loadStats() {
    try {
      const students = await API.get("/students");
      const teachers = await API.get("/teachers");
      const attendance = await API.get("/attendance/today");

      setStats({
        students: students.data.length,
        teachers: teachers.data.length,
        present: attendance.data.present,
        absent: attendance.data.absent,
      });
    } catch (e) {
      console.log(e);
    }
  }

  const cards = [
    {
      title: "Students",
      value: stats.students,
      icon: <FaUserGraduate size={28} />,
      color: "bg-blue-500",
    },
    {
      title: "Teachers",
      value: stats.teachers,
      icon: <FaChalkboardTeacher size={28} />,
      color: "bg-green-500",
    },
    {
      title: "Present Today",
      value: stats.present,
      icon: <FaCheckCircle size={28} />,
      color: "bg-emerald-500",
    },
    {
      title: "Absent Today",
      value: stats.absent,
      icon: <FaTimesCircle size={28} />,
      color: "bg-red-500",
    },
  ];

  return (
    <div className="min-h-screen bg-slate-100 p-8">
      <div className="mb-8">
        <h1 className="text-4xl font-bold text-slate-800">
          Smart Attendance AI Dashboard
        </h1>

        <p className="text-gray-500 mt-2">
          AI-powered Face Recognition Attendance System
        </p>

        <p className="text-gray-500 mt-2">Welcome to Smart Attendance AI</p>
        <p className="text-xl font-semibold text-blue-600 mt-3">
          {time.toLocaleDateString()}|{time.toLocaleTimeString()}
        </p>
      </div>

      {/* Statistics Cards */}

      <div className="grid grid-cols-1 md:grid-cols-2 xl:grid-cols-4 gap-6">
        {cards.map((card, index) => (
          <div
            key={index}
            className="bg-white rounded-2xl shadow-lg p-6 flex justify-between items-center hover:shadow-xl transition"
          >
            <div>
              <p className="text-gray-500">{card.title}</p>

              <h2 className="text-4xl font-bold mt-2">{card.value}</h2>
            </div>

            <div className={`${card.color} text-white p-5 rounded-2xl`}>
              {card.icon}
            </div>
          </div>
        ))}
      </div>

      {/* Quick Actions */}

      <div className="mt-10">
        <h2 className="text-2xl font-bold mb-5">Quick Actions</h2>

        <div className="grid md:grid-cols-2 xl:grid-cols-4 gap-5">
          <button className="bg-blue-600 text-white rounded-xl py-4 font-semibold hover:bg-blue-700 transition">
            Student Management
          </button>

          <button className="bg-green-600 text-white rounded-xl py-4 font-semibold hover:bg-green-700 transition">
            Face Registration
          </button>

          <button className="bg-purple-600 text-white rounded-xl py-4 font-semibold hover:bg-purple-700 transition">
            Live Recognition
          </button>

          <button className="bg-orange-500 text-white rounded-xl py-4 font-semibold hover:bg-orange-600 transition">
            Attendance Reports
          </button>
        </div>
      </div>

      {/* Placeholder Panels */}

      <div className="grid xl:grid-cols-2 gap-6 mt-10">
        <div className="bg-white rounded-2xl shadow-lg p-6 h-80">
          <h2 className="text-xl font-bold mb-4">
            Today's Attendance Analytics
          </h2>

          <div className="flex items-center justify-center h-56 text-gray-400 border-2 border-dashed rounded-xl">
            <AttendanceChart />
          </div>
        </div>

        <div className="bg-white rounded-2xl shadow-lg p-6 h-80">
          <h2 className="text-xl font-bold mb-4">Live Recognition Logs</h2>

          <div className="flex items-center justify-center h-56 text-gray-400 border-2 border-dashed rounded-xl">
            <RecentAttendance />
          </div>
        </div>
      </div>
    </div>
  );
}
