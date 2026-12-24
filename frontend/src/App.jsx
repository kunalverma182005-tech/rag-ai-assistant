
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
      const response = await fetch(
        "http://127.0.0.1:8000/chat",
        {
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
