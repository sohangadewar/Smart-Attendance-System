import { useEffect, useRef, useState } from "react";
import { registerFace } from "../services/faceService";
import { useLocation } from "react-router-dom";

export default function FaceRegistration() {
  const location = useLocation();
  const studentId = location.state?.studentId;
  const [loading, setLoading] = useState(false);
  const [cameraOn, setCameraOn] = useState(false);
  const [recognizedStudent, setRecognizedStudent] = useState(null);
  const [loadingRecognition, setLoadingRecognition] = useState(false);

  const videoRef = useRef(null);
  const canvasRef = useRef(null);

  useEffect(() => {
    async function startCamera() {
      if (!cameraOn) return;

      try {
        const stream = await navigator.mediaDevices.getUserMedia({
          video: true,
        });

        if (videoRef.current) {
          videoRef.current.srcObject = stream;
        }
      } catch (error) {
        console.error(error);
        alert("Unable to access camera.");
      }
    }

    startCamera();

    return () => {
      if (videoRef.current?.srcObject) {
        videoRef.current.srcObject.getTracks().forEach((track) => track.stop());
      }
    };
  }, [cameraOn]);

  function closeCamera() {
    if (videoRef.current?.srcObject) {
      videoRef.current.srcObject.getTracks().forEach((track) => track.stop());
    }

    setCameraOn(false);
  }
  async function captureFace() {
    const video = videoRef.current;
    const canvas = canvasRef.current;

    if (!video || !canvas) {
      alert("Camera is not ready.");
      return;
    }

    if (!studentId) {
      alert("Student ID not found.");
      return;
    }

    setLoading(true);

    canvas.width = video.videoWidth;
    canvas.height = video.videoHeight;

    const ctx = canvas.getContext("2d");
    ctx.drawImage(video, 0, 0);

    const image = canvas.toDataURL("image/jpeg");

    try {
      const response = await registerFace(studentId, image);

      setRecognizedStudent(response);

      alert("✅ Face Registered Successfully!");

      console.log(response);

      closeCamera();
    } catch (error) {
      console.error(error);

      if (error.response) {
        alert(error.response.data.detail || "Face registration failed.");
      } else {
        alert("Unable to register face.");
      }
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="p-8">
      <h1 className="text-3xl font-bold">Face Registration</h1>

      <p className="text-gray-500 mt-2">
        Register a student's face for AI attendance.
        <span className="mt-3 text-lg font-semibold text-blue-600 block">
          Roll Number: {studentId}
        </span>
      </p>

      <div className="bg-white rounded-2xl shadow-lg p-8 mt-8">
        {!cameraOn ? (
          <button
            onClick={() => setCameraOn(true)}
            className="bg-blue-600 hover:bg-blue-700 text-white px-6 py-3 rounded-xl"
          >
            Open Camera
          </button>
        ) : (
          <div className="flex flex-col items-center">
            <video
              ref={videoRef}
              autoPlay
              playsInline
              muted
              className="rounded-xl border w-[500px]"
            />

            <canvas ref={canvasRef} className="hidden" />

            <div className="flex gap-4 mt-5">
              <button
                onClick={captureFace}
                disabled={loading}
                className={`px-6 py-3 rounded-xl text-white transition ${
                  loading
                    ? "bg-gray-500 cursor-not-allowed"
                    : "bg-green-600 hover:bg-green-700"
                }`}
              >
                {loading ? "Registering..." : "Register Face"}
              </button>

              <button
                onClick={closeCamera}
                className="bg-red-600 hover:bg-red-700 text-white px-6 py-3 rounded-xl"
              >
                Close Camera
              </button>
            </div>

            {loading && (
              <p className="mt-4 text-blue-600 font-semibold animate-pulse">
                Processing face... Please wait.
              </p>
            )}
          </div>
        )}
      </div>

      {recognizedStudent && (
        <div className="mt-8 bg-white rounded-2xl shadow-xl p-8 border border-green-300">
          <div className="bg-white text-green-700 rounded-xl p-4 mt-5 animate-bounce">
            <h2 className="text-xl font-bold">
              ✅ Attendance Marked Successfully
            </h2>
          </div>
          <div className="space-y-3">
            <p>
              <strong>Name:</strong> {recognizedStudent.student.full_name}
            </p>

            <p>
              <strong>Roll Number:</strong>{" "}
              {recognizedStudent.student.student_id}
            </p>

            <p>
              
                <strong>Class:</strong> {recognizedStudent.student.class_name}
          
            </p>

            <p>
              <strong>Section:</strong> {recognizedStudent.student.section}
            </p>

            <p>
              <strong>Confidence:</strong> {recognizedStudent.confidence}%
            </p>

            <p>
              <strong>Time:</strong> {new Date().toLocaleTimeString()}
            </p>
          </div>
        </div>
      )}
    </div>
  );
}
