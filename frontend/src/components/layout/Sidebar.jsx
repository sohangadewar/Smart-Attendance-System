import {
  FaHome,
  FaUserGraduate,
  FaChalkboardTeacher,
  FaCamera,
  FaVideo,
  FaCalendarCheck,
  FaChartBar,
  FaRobot,
  FaCog,
} from "react-icons/fa";
import { FaPlayCircle } from "react-icons/fa";
import { NavLink } from "react-router-dom";

const menuItems = [
  { name: "Dashboard", path: "/", icon: <FaHome /> },
  { name: "Students", path: "/students", icon: <FaUserGraduate /> },
  { name: "Teachers", path: "/teachers", icon: <FaChalkboardTeacher /> },
  { name: "Face Registration", path: "/face-registration", icon: <FaCamera /> },
  { name: "Live Recognition", path: "/live-recognition", icon: <FaVideo /> },
  { name: "Attendance", path: "/attendance", icon: <FaCalendarCheck /> },
  { name: "Reports", path: "/reports", icon: <FaChartBar /> },
  { name: "Jarvis AI", path: "/jarvis", icon: <FaRobot /> },
  { name: "Settings", path: "/settings", icon: <FaCog /> },
  { name: "Start Attendance", path: "/start-attendance", icon: <FaPlayCircle /> },
  { name: "Teacher Dashboard", path: "/teacher-dashboard", icon: <FaChalkboardTeacher /> },
];

export default function Sidebar() {
  return (
    <aside className="w-72 bg-slate-900 text-white min-h-screen shadow-2xl flex flex-col">
      {/* Logo */}

      <div className="p-6 border-b border-slate-700">
        <h1 className="text-2xl font-bold text-blue-400">
          Smart Attendance AI
        </h1>

        <p className="text-gray-400 text-sm mt-2">
          AI Powered Attendance System
        </p>
      </div>

      {/* Navigation */}

      <nav className="flex-1 p-4">
        {menuItems.map((item) => (
          <NavLink
            key={item.name}
            to={item.path}
            className={({ isActive }) =>
              `flex items-center gap-4 px-4 py-3 rounded-xl mb-2 transition-all duration-300 ${
                isActive
                  ? "bg-blue-600 text-white shadow-lg"
                  : "text-gray-300 hover:bg-slate-800 hover:text-white"
              }`
            }
          >
            <span className="text-xl">{item.icon}</span>

            <span className="font-medium">{item.name}</span>
          </NavLink>
        ))}
      </nav>

      {/* Footer */}

      <div className="border-t border-slate-700 p-5">
        <p className="text-sm text-gray-400">Version 1.0</p>

        <p className="text-xs text-gray-500 mt-1">© 2026 Smart Attendance AI</p>
      </div>
    </aside>
  );
}
