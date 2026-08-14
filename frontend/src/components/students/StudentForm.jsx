import { useEffect, useState } from "react";

export default function StudentForm({
  onSubmit,
  loading = false,
  initialData = null,
  isEditing = false,
}) {
  const [form, setForm] = useState({
    student_id: "",
    full_name: "",
    class_name: "",
    section: "",
    college: "",
    student_phone: "",
    parent_name: "",
    parent_phone: "",
    email: "",
  });

  useEffect(() => {
    if (initialData) {
      setForm({
        student_id: initialData.student_id || "",
        full_name: initialData.full_name || "",
        class_name: initialData.class_name || "",
        section: initialData.section || "",
        college: initialData.college || "",
        student_phone: initialData.student_phone || "",
        parent_name: initialData.parent_name || "",
        parent_phone: initialData.parent_phone || "",
        email: initialData.email || "",
      });
    }
  }, [initialData]);

  function handleChange(e) {
    setForm({
      ...form,
      [e.target.name]: e.target.value,
    });
  }

  function handleSubmit(e) {
    e.preventDefault();
    onSubmit(form);
  }

  return (
    <form onSubmit={handleSubmit} className="space-y-5">
      <div className="grid md:grid-cols-2 gap-5">
        <div>
          <label className="block mb-2 font-medium">Roll Number</label>

          <div className="flex">
            <span className="bg-gray-100 border border-r-0 rounded-l-lg px-4 flex items-center font-semibold text-gray-700">
              25EU08R
            </span>

            <input
              type="text"
              placeholder="0001"
              maxLength={4}
              value={form.student_id.replace("25EU08R", "")}
              onChange={(e) => {
                const value = e.target.value.replace(/\D/g, "").slice(0, 4);

                setForm({
                  ...form,
                  student_id: `25EU08R${value}`,
                });
              }}
              className="border rounded-r-lg p-3 w-full"
              required
            />
          </div>
        </div>

        <input
          name="full_name"
          placeholder="Full Name"
          value={form.full_name}
          onChange={handleChange}
          className="border rounded-lg p-3"
          required
        />

        <input
          name="class_name"
          placeholder="Class"
          value={form.class_name}
          onChange={handleChange}
          className="border rounded-lg p-3"
          required
        />

        <input
          name="section"
          placeholder="Section"
          value={form.section}
          onChange={handleChange}
          className="border rounded-lg p-3"
          required
        />

        <input
          name="college"
          placeholder="College"
          value={form.college}
          onChange={handleChange}
          className="border rounded-lg p-3"
          required
        />

        <input
          name="student_phone"
          placeholder="Student Phone"
          value={form.student_phone}
          onChange={handleChange}
          className="border rounded-lg p-3"
          required
        />

        <input
          name="parent_name"
          placeholder="Parent Name"
          value={form.parent_name}
          onChange={handleChange}
          className="border rounded-lg p-3"
          required
        />

        <input
          name="parent_phone"
          placeholder="Parent Phone"
          value={form.parent_phone}
          onChange={handleChange}
          className="border rounded-lg p-3"
          required
        />
      </div>

      <input
        type="email"
        name="email"
        placeholder="Email Address"
        value={form.email}
        onChange={handleChange}
        className="border rounded-lg p-3 w-full"
        required
      />

      <button
        type="submit"
        disabled={loading}
        className="w-full bg-blue-600 hover:bg-blue-700 text-white py-3 rounded-lg font-semibold disabled:bg-gray-400"
      >
        {loading ? "Saving..." : isEditing ? "Update Student" : "Add Student"}
      </button>
    </form>
  );
}
