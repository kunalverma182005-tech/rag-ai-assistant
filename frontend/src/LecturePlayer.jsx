
import { useState, useEffect } from "react";
import { BookOpen, PlayCircle } from "lucide-react";

function LecturePlayer() {
  const [lectures, setLectures] = useState([]);
  const [selectedLecture, setSelectedLecture] = useState(null);
  const [error, setError] = useState("");

  const API_URL = "http://127.0.0.1:8000";

  useEffect(() => {
    fetch(`${API_URL}/lectures`)
      .then((response) => {
        if (!response.ok) {
          throw new Error("Failed to load lectures");
        }
        return response.json();
      })
      .then((data) => setLectures(data))
      .catch(() => setError("Unable to load lectures"));
  }, []);

  return (
    <div className="lecture-library">
      <h2>
        <BookOpen size={22} /> Lecture Library
      </h2>

      {error && <p>{error}</p>}

      <div className="lecture-list">
        {lectures.map((lecture) => (
          <button
            key={lecture.number}
            className="lecture-button"
            onClick={() => setSelectedLecture(lecture)}
          >
            <PlayCircle size={20} />
            {lecture.title}
          </button>
        ))}
      </div>

      {selectedLecture && (
        <div className="video-container">
          <h3>{selectedLecture.title}</h3>

          <video
            key={selectedLecture.filename}
            controls
            width="100%"
            preload="metadata"
            src={`${API_URL}/videos/${encodeURIComponent(
              selectedLecture.filename
            )}`}
          />
        </div>
      )}
    </div>
  );
}

export default LecturePlayer;
