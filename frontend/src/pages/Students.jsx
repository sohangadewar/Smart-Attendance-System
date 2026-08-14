import { useEffect, useMemo, useState } from "react";
import { useNavigate } from "react-router-dom";
import {
  getStudents,
  deleteStudent,
  updateStudent,
} from "../services/studentService";

import StudentTable from "../components/students/StudentTable";
import StudentSearch from "../components/students/StudentSearch";
import StudentFilter from "../components/students/StudentFilter";
import StudentPagination from "../components/students/StudentPagination";
import StudentModal from "../components/students/StudentModal";

const ITEMS_PER_PAGE = 10;

export default function Students() {
  const navigate = useNavigate();

  const [students, setStudents] = useState([]);
  const [search, setSearch] = useState("");
  const [selectedClass, setSelectedClass] = useState("");
  const [selectedSection, setSelectedSection] = useState("");
  const [currentPage, setCurrentPage] = useState(1);
  const [showModal, setShowModal] = useState(false);
  const [editingStudent, setEditingStudent] = useState(null);
  const [isEditing, setIsEditing] = useState(false);

  useEffect(() => {
    loadStudents();
  }, []);


async function loadStudents() {
  try {
    const data = await getStudents();

    console.log("Students from API:", data);

    setStudents(data);
  } catch (error) {
    console.error(error);
    alert("Unable to load students.");
  }
}

  async function handleDelete(studentId) {
    const confirmDelete = window.confirm(
      "Are you sure you want to delete this student?",
    );

    if (!confirmDelete) return;

    try {
      await deleteStudent(studentId);

      alert("✅ Student deleted successfully.");

      loadStudents();
    } catch (error) {
      console.error(error);

      alert("❌ Failed to delete student.");
    }
  }

  function handleRegisterFace(studentId) {
    navigate("/face-registration", {
      state: {
        studentId,
      },
    });
  }

  function handleEdit(student) {
    setEditingStudent(student);
    setIsEditing(true);
    setShowModal(true);
  }

  const filteredStudents = useMemo(() => {
    return students.filter((student) => {
      const matchesSearch =
        student.full_name.toLowerCase().includes(search.toLowerCase()) ||
        student.student_id.toLowerCase().includes(search.toLowerCase());

      const matchesClass =
        selectedClass === "" || student.class_name === selectedClass;

      const matchesSection =
        selectedSection === "" || student.section === selectedSection;

      return matchesSearch && matchesClass && matchesSection;
    });
  }, [students, search, selectedClass, selectedSection]);

  const totalPages = Math.max(
    1,
    Math.ceil(filteredStudents.length / ITEMS_PER_PAGE),
  );

  const paginatedStudents = filteredStudents.slice(
    (currentPage - 1) * ITEMS_PER_PAGE,
    currentPage * ITEMS_PER_PAGE,
  );

  return (
    <div className="p-8">
      <div className="mb-6">
        <h1 className="text-3xl font-bold">Student Management</h1>

        <p className="text-gray-500 mt-1">Manage all registered students</p>
      </div>

      <StudentSearch
        search={search}
        setSearch={setSearch}
        onAddStudent={() => {
          setEditingStudent(null);
          setIsEditing(false);
          setShowModal(true);
        }}
      />

      <StudentFilter
        selectedClass={selectedClass}
        setSelectedClass={setSelectedClass}
        selectedSection={selectedSection}
        setSelectedSection={setSelectedSection}
      />

      <StudentTable
        students={paginatedStudents}
        onDelete={handleDelete}
        onEdit={handleEdit}
        onRegisterFace={handleRegisterFace}
      />

      <StudentPagination
        currentPage={currentPage}
        totalPages={totalPages}
        setCurrentPage={setCurrentPage}
      />

      {showModal && (
        <StudentModal
          onClose={() => {
            setShowModal(false);
            setEditingStudent(null);
            setIsEditing(false);
          }}
          onSuccess={loadStudents}
          editingStudent={editingStudent}
          isEditing={isEditing}
        />
      )}
    </div>
  );
}