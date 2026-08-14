import {
  LineChart,
  Line,
  CartesianGrid,
  XAxis,
  YAxis,
  Tooltip,
  ResponsiveContainer,
} from "recharts";

const data = [
  { day: "Mon", attendance: 420 },
  { day: "Tue", attendance: 435 },
  { day: "Wed", attendance: 440 },
  { day: "Thu", attendance: 450 },
  { day: "Fri", attendance: 460 },
  { day: "Sat", attendance: 455 },
];

export default function AttendanceChart() {
  return (
    <ResponsiveContainer width="100%" height={280}>
      <LineChart data={data}>
        <CartesianGrid strokeDasharray="3 3" />

        <XAxis dataKey="day" />

        <YAxis />

        <Tooltip />

        <Line
          type="monotone"
          dataKey="attendance"
          stroke="#2563EB"
          strokeWidth={4}
        />
      </LineChart>
    </ResponsiveContainer>
  );
}