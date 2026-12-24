import { useState } from "react";
import { BookOpen, PlayCircle } from "lucide-react";

const lectures = [
  {
    number: 3,
    title: "Lecture 3 - Iteration",
    videoId: "lzYrMcI92kw",
  },
  {
    number: 5,
    title: "Lecture 5 - Floats and Approximation Methods",
    videoId: "OF2sr5e7PrY",
  },
];

function LecturePlayer() {
  const [selectedLecture, setSelectedLecture] = useState(null);

  return (
    <div className="lecture-library">
      <h2>
        <BookOpen size={22} /> Lecture Library
      </h2>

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

          <iframe
            key={selectedLecture.videoId}
            width="100%"
            style={{
              aspectRatio: "16/9",
              border: "none",
              borderRadius: "10px",
            }}
            src={`https://www.youtube.com/embed/${selectedLecture.videoId}`}
            title={selectedLecture.title}
            allow="accelerometer; autoplay; encrypted-media; picture-in-picture"
            allowFullScreen
          />

          <a
            href={`https://www.youtube.com/watch?v=${selectedLecture.videoId}`}
            target="_blank"
            rel="noreferrer"
          >
            Watch on YouTube
          </a>
        </div>
      )}

      <p>Source: MIT OpenCourseWare</p>
      <p>Instructor: Ana Bell</p>
      <p>License: CC BY-NC-SA</p>
    </div>
  );
}

export default LecturePlayer;