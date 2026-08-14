import { markAttendance } from "../services/attendanceService";

import { useEffect, useRef, useState } from "react";
import { recognizeFace } from "../services/faceService";

export default function LiveRecognition() {
  const videoRef = useRef(null);
  const canvasRef = useRef(null);

  const [cameraOn, setCameraOn] = useState(false);
  const [recognizing, setRecognizing] = useState(false);
  const [loading, setLoading] = useState(false);

  const [result, setResult] = useState(null);
  const [message, setMessage] = useState("");

  let intervalRef = useRef(null);

  // Start Camera
  const startCamera = async () => {
    try {
      const stream = await navigator.mediaDevices.getUserMedia({
        video: true,
      });

      videoRef.current.srcObject = stream;
      setCameraOn(true);
    } catch (err) {
      alert("Unable to access camera.");
      console.log(err);
    }
  };

  // Stop Camera
  const stopCamera = () => {
    const stream = videoRef.current?.srcObject;

    if (stream) {
      stream.getTracks().forEach((track) => track.stop());
    }

    videoRef.current.srcObject = null;
    setCameraOn(false);
  };

  // Capture Image
  const captureImage = () => {
    const video = videoRef.current;
    const canvas = canvasRef.current;

    canvas.width = video.videoWidth;
    canvas.height = video.videoHeight;

    const ctx = canvas.getContext("2d");

    ctx.drawImage(video, 0, 0);

    return canvas.toDataURL("image/jpeg");
  };

  // Recognize Face
  const recognize = async () => {
    if (loading) return;

    try {
      setLoading(true);

      const image = captureImage();

      const data = await recognizeFace(image);

      setResult(data);

      if (data.success) {
        setMessage(data.message || "Attendance Marked");
      } else {
        setMessage("Face Not Recognized");
      }
    } catch (err) {
      console.log(err);
      setMessage("Recognition Failed");
    } finally {
      setLoading(false);
    }
  };

  // Start Recognition
  const startRecognition = () => {
    if (recognizing) return;

    setRecognizing(true);

    intervalRef.current = setInterval(() => {
      recognize();
    }, 2000);
  };

  // Stop Recognition
  const stopRecognition = () => {
    setRecognizing(false);

    if (intervalRef.current) {
      clearInterval(intervalRef.current);
    }
  };

  useEffect(() => {
    startCamera();

    return () => {
      stopRecognition();
      stopCamera();
    };
  }, []);

  return (
    <div className="max-w-5xl mx-auto">

      <h1 className="text-3xl font-bold mb-6">
        Live Face Recognition
      </h1>

      <div className="grid md:grid-cols-2 gap-6">

        <div className="bg-white rounded-xl shadow-lg p-4">

          <video
            ref={videoRef}
            autoPlay
            playsInline
            className="rounded-lg w-full"
          />

          <canvas
            ref={canvasRef}
            className="hidden"
          />

          <div className="flex gap-3 mt-5">

            {!recognizing ? (
              <button
                onClick={startRecognition}
                className="bg-green-600 hover:bg-green-700 text-white px-5 py-2 rounded-lg"
              >
                Start Recognition
              </button>
            ) : (
              <button
                onClick={stopRecognition}
                className="bg-red-600 hover:bg-red-700 text-white px-5 py-2 rounded-lg"
              >
                Stop Recognition
              </button>
            )}

          </div>

        </div>

        <div className="bg-white rounded-xl shadow-lg p-6">

          <h2 className="text-xl font-semibold mb-4">
            Recognition Result
          </h2>

          {loading && (
            <p className="text-blue-600 font-medium">
              Recognizing...
            </p>
          )}

          {message && (
            <p className="mb-4 font-semibold">
              {message}
            </p>
          )}

          {result && result.success && (
            <div className="space-y-3">

              <div>
                <span className="font-bold">
                  Student ID :
                </span>{" "}
                {result.student_id}
              </div>

              <div>
                <span className="font-bold">
                  Name :
                </span>{" "}
                {result.name}
              </div>

              <div>
                <span className="font-bold">
                  Confidence :
                </span>{" "}
                {result.confidence
                  ? `${(result.confidence * 100).toFixed(2)}%`
                  : "N/A"}
              </div>

            </div>
          )}

          {!result && (
            <p className="text-gray-500">
              Waiting for recognition...
            </p>
          )}

        </div>

      </div>

      <div className="mt-6 bg-blue-50 border border-blue-200 rounded-lg p-4">
        <p className="text-blue-700">
          Camera Status :
          <span className="font-semibold ml-2">
            {cameraOn ? "Connected" : "Disconnected"}
          </span>
        </p>

        <p className="text-blue-700">
          Recognition :
          <span className="font-semibold ml-2">
            {recognizing ? "Running" : "Stopped"}
          </span>
        </p>
      </div>

    </div>
  );
}