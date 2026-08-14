import { BrowserRouter, Routes, Route } from "react-router-dom";

import Sidebar from "./components/layout/Sidebar";
import Navbar from "./components/layout/Navbar";

import Dashboard from "./pages/Dashboard";
import Students from "./pages/Students";
import Teachers from "./pages/Teachers";
import Attendance from "./pages/Attendance";
import Reports from "./pages/Reports";
import FaceRegistration from "./pages/FaceRegistration";
import LiveRecognition from "./pages/LiveRecognition";
import Settings from "./pages/Settings";
import StartAttendance from "./pages/StartAttendance";
import TeacherDashboard from "./pages/TeacherDashboard";

function App() {
  return (
    <BrowserRouter>
      <div className="flex h-screen bg-slate-100">
        <Sidebar />

        <div className="flex-1 flex flex-col">
          <Navbar />

          <main className="flex-1 p-6 overflow-auto">
            <Routes>
              <Route path="/" element={<Dashboard />} />
              <Route path="/students" element={<Students />} />
              <Route path="/teachers" element={<Teachers />} />
              <Route path="/attendance" element={<Attendance />} />
              <Route path="/reports" element={<Reports />} />
              <Route path="/face-registration" element={<FaceRegistration />} />
              <Route path="/live-recognition" element={<LiveRecognition />} />
              <Route path="/settings" element={<Settings />} />
              <Route path="/start-attendance" element={<StartAttendance />} />
              <Route path="/teacher-dashboard" element={<TeacherDashboard />} />
            </Routes>
          </main>
        </div>
      </div>
    </BrowserRouter>
  );
}

export default App;
