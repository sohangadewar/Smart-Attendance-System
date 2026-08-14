const records = [
  {
    id: "STU001",
    name: "Sohan Gadewar",
    time: "09:00 AM",
    status: "Present",
  },
  {
    id: "STU002",
    name: "Rahul Sharma",
    time: "09:03 AM",
    status: "Present",
  },
  {
    id: "STU003",
    name: "Priya Singh",
    time: "09:05 AM",
    status: "Present",
  },
];

export default function RecentAttendance() {
  return (
    <table className="w-full">

      <thead>

        <tr className="border-b">

          <th className="text-left py-3">ID</th>

          <th className="text-left">Name</th>

          <th className="text-left">Time</th>

          <th className="text-left">Status</th>

        </tr>

      </thead>

      <tbody>

        {records.map((student) => (

          <tr key={student.id} className="border-b">

            <td className="py-4">{student.id}</td>

            <td>{student.name}</td>

            <td>{student.time}</td>

            <td>

              <span className="bg-green-100 text-green-700 px-3 py-1 rounded-full">
                {student.status}
              </span>

            </td>

          </tr>

        ))}

      </tbody>

    </table>
  );
}