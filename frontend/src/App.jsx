
import { useState } from "react";
import ReactMarkdown from "react-markdown";
import { Send, GraduationCap } from "lucide-react";
import "./App.css";
import LecturePlayer from "./LecturePlayer";


function App() {
  const [question, setQuestion] = useState("");
  const [messages, setMessages] = useState([]);
  const [loading, setLoading] = useState(false);

  const sendQuestion = async () => {
    if (!question.trim() || loading) return;

    const userQuestion = question;

    setMessages((prev) => [
      ...prev,
      {
        role: "user",
        content: userQuestion,
      },
    ]);

    setQuestion("");
    setLoading(true);

    try {
      const response = await fetch(`${import.meta.env.VITE_API_URL}/chat`, {
          method: "POST",
          headers: {
            "Content-Type": "application/json",
          },
          body: JSON.stringify({
            question: userQuestion,
          }),
        }
      );

      if (!response.ok) {
        throw new Error("API request failed");
      }

      const data = await response.json();

      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content: data.answer || "No answer received.",
          sources: data.sources || [],
        },
      ]);
    } catch (error) {
      console.error(error);

      setMessages((prev) => [
        ...prev,
        {
          role: "assistant",
          content: "Unable to connect to the backend.",
        },
      ]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="app">
      <header>
        <GraduationCap size={32} />
        <h1>AI Teaching Assistant</h1>
        <div className="educational-disclaimer">
  <strong>
    Personal Learning & Technical Demonstration
  </strong>

  <span>
    Non-commercial project. Not for sale or monetization.
  </span>

  <span>
    Lecture credits: MIT OpenCourseWare ·
    <a
      href="https://creativecommons.org/licenses/by-nc-sa/4.0/"
      target="_blank"
      rel="noreferrer"
    >
      CC BY-NC-SA
    </a>
  </span>

  <span>
    Independent project. Not affiliated with MIT.
  </span>
</div>
      </header>

      <LecturePlayer />

      <div className="chat-container">
        {messages.length === 0 && (
          <div className="welcome">
            <GraduationCap size={60} />
            <h2>What do you want to learn today?</h2>
            <p>Ask questions about your lectures.</p>
          </div>
        )}

        {messages.map((message, index) => (
          <div
            key={index}
            className={`message ${message.role}`}
          >
            <strong>
              {message.role === "user"
                ? "You"
                : "AI Tutor"}
            </strong>

            <ReactMarkdown>
              {message.content}
            </ReactMarkdown>
            {message.sources?.length > 0 && (
  <div className="lecture-sources">
    <h4>Relevant Lecture Sections</h4>

    {message.sources.map((source, i) => {
      const videoId = {
        "3": "lzYrMcI92kw",
        "5": "OF2sr5e7PrY"
      }[source.number];

      const seconds = Math.floor(source.start);
      const minutes = Math.floor(seconds / 60);
      const remaining = String(seconds % 60).padStart(2, "0");

      if (!videoId || !Number.isFinite(seconds)) return null;

      return (
        <div key={i}>
          <a
            href={`https://www.youtube.com/watch?v=${videoId}&t=${seconds}s`}
            target="_blank"
            rel="noreferrer"
          >
            Lecture {source.number} — {minutes}:{remaining}
          </a>
        </div>
      );
    })}
  </div>
)}
          </div>
        ))}

        {loading && (
          <p className="loading">
            Searching lectures and generating answer...
          </p>
        )}
      </div>

      <div className="input-container">
        <input
          value={question}
          onChange={(e) => setQuestion(e.target.value)}
          onKeyDown={(e) => {
            if (e.key === "Enter") sendQuestion();
          }}
          placeholder="Ask anything about your lectures..."
        />

        <button
          onClick={sendQuestion}
          disabled={loading || !question.trim()}
        >
          <Send size={20} />
        </button>
      </div>
    </div>
  );
}

export default App;
