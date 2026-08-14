export default function StudentFilter({
  selectedClass,
  setSelectedClass,
  selectedSection,
  setSelectedSection,
}) {
  return (
    <div className="bg-white rounded-xl shadow p-5 mb-6 flex flex-wrap gap-4">

      <select
        value={selectedClass}
        onChange={(e) => setSelectedClass(e.target.value)}
        className="border rounded-lg px-4 py-3"
      >
        <option value="">All Classes</option>
        <option>B.Tech 1st Year</option>
        <option>B.Tech 2nd Year</option>
        <option>B.Tech 3rd Year</option>
        <option>B.Tech 4th Year</option>
      </select>

      <select
        value={selectedSection}
        onChange={(e) => setSelectedSection(e.target.value)}
        className="border rounded-lg px-4 py-3"
      >
        <option value="">All Sections</option>
        <option>A</option>
        <option>B</option>
        <option>C</option>
      </select>

    </div>
  );
}