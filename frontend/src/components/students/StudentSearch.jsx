export default function StudentSearch({
  search,
  setSearch,
  onAddStudent,
}) {
  return (
    <div className="bg-white rounded-xl shadow p-5 mb-6 flex flex-col md:flex-row gap-4 justify-between items-center">

      <input
        type="text"
        placeholder="🔍 Search by Student ID or Name..."
        value={search}
        onChange={(e) => setSearch(e.target.value)}
        className="border rounded-lg px-4 py-3 w-full md:w-96 focus:outline-none focus:ring-2 focus:ring-blue-500"
      />

      <button
        onClick={onAddStudent}
        className="bg-blue-600 hover:bg-blue-700 text-white px-6 py-3 rounded-lg font-semibold transition"
      >
        + Add Student
      </button>

    </div>
  );
}