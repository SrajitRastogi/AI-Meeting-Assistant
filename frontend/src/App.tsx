import { useState } from "react";
import axios from "axios";

type ActionItem = {
  owner: string;
  task: string;
  deadline?: string | null;
};

type Insights = {
  action_items: ActionItem[];
  decisions: string[];
  issues: string[];
};

type ChatMessage = {
  role: "user" | "assistant";
  content: string;
};

function App() {
  const [text, setText] = useState<string>("");
  const [insights, setInsights] = useState<Insights | null>(null);
  const [loading, setLoading] = useState<boolean>(false);
  const [chat, setChat] = useState<ChatMessage[]>([]);
  const [question, setQuestion] = useState("");
  const [chatLoading, setChatLoading] = useState(false);
  const [fileLoading, setFileLoading] = useState(false);

  const handleFileUpload = async (e: React.ChangeEvent<HTMLInputElement>) => {
    const file = e.target.files?.[0];
    if (!file) return;
  
    const formData = new FormData();
    formData.append("file", file);
  
    setFileLoading(true);
    setInsights(null);
    setChat([]);
  
    try {
      await axios.post("http://127.0.0.1:8000/upload_file", formData, {
        headers: {
          "Content-Type": "multipart/form-data",
        },
      });
  
      // small delay (same as before)
      await new Promise((res) => setTimeout(res, 500));
  
      const res = await axios.get("http://127.0.0.1:8000/insights");
      setInsights(res.data);
  
    } catch (err) {
      console.error(err);
    }
  
    setFileLoading(false);
  };

  const handleUpload = async () => {
    if (!text) return;

    setLoading(true);
    setInsights(null);
    setChat([]);

    try {
      // Upload transcript
      await axios.post("http://127.0.0.1:8000/upload", null, {
        params: { text }
      });
      
      await new Promise((resolve) => setTimeout(resolve, 500));
      // Get insights
      const res = await axios.get<Insights>("http://127.0.0.1:8000/insights");

      setInsights(res.data);
    } catch (err) {
      console.error(err);
    }

    setLoading(false);
  };

  const handleAsk = async () => {
    if (!question) return;

    
  
    const userMessage: ChatMessage = {
      role: "user",
      content: question,
    };

    const q = question;
  
    setChat((prev) => [...prev, userMessage]);
    setQuestion("");
    setChatLoading(true);
    
    const historyString = chat
      .slice(-4) // last 2 exchanges (user + bot)
      .map((msg) => `${msg.role}: ${msg.content}`)
      .join("\n");
  
    try {
      const res = await axios.get("http://127.0.0.1:8000/query", {
        params: { q: q,
          history: historyString,
         },
      });
  
      const botMessage: ChatMessage = {
        role: "assistant",
        content: res.data.answer,
      };
  
      setChat((prev) => [...prev, botMessage]);
    } catch (err) {
      console.error(err);
    }
  
    setChatLoading(false);
  };

  return (
    <div style={{ padding: "30px", fontFamily: "Arial" }}>
      <h1>AI Meeting Assistant</h1>

      <textarea
        rows={6}
        cols={80}
        placeholder="Paste meeting transcript..."
        value={text}
        onChange={(e) => setText(e.target.value)}
      />

      <br /><br />

      <button onClick={handleUpload}>
        {loading ? "Processing..." : "Upload & Analyze"}
      </button>

      <hr />

      {insights && !("error" in insights) && (
        <div style={{ marginTop: "40px" }}>
          <h2 style={{ textAlign: "center" }}>Insights</h2>

          <div style={{ display: "flex", gap: "20px", marginTop: "20px" }}>

            {/* Action Items */}
            <div style={{
              flex: 1,
              background: "#1e293b",
              padding: "20px",
              borderRadius: "10px"
            }}>
              <h3>Action Items</h3>

              {(insights.action_items || []).map((item, idx) => (
                <div key={idx} style={{ marginBottom: "15px" }}>
                  <div><b>{item.owner}</b></div>
                  <div>{item.task}</div>
                  <small style={{ color: "#94a3b8" }}>
                    {item.deadline || "No deadline"}
                  </small>
                </div>
              ))}
            </div>

            {/* Decisions */}
            <div style={{
              flex: 1,
              background: "#1e293b",
              padding: "20px",
              borderRadius: "10px"
            }}>
              <h3>Decisions</h3>

              {(insights.decisions || []).map((d, idx) => (
                <div key={idx} style={{ marginBottom: "10px" }}>
                  • {d}
                </div>
              ))}
            </div>

            {/* Issues */}
            <div style={{
              flex: 1,
              background: "#1e293b",
              padding: "20px",
              borderRadius: "10px"
            }}>
              <h3>Issues</h3>

              {(insights.issues || []).map((i, idx) => (
                <div key={idx} style={{ marginBottom: "10px" }}>
                  • {i}
                </div>
              ))}
            </div>

          </div>
        </div>
      )}
      <hr style={{ marginTop: "40px" }} />

<h2>Chat with Meeting</h2>

<div
  style={{
    border: "1px solid #ccc",
    borderRadius: "10px",
    padding: "15px",
    height: "300px",
    overflowY: "auto",
    marginBottom: "10px",
  }}
>
  {chat.map((msg, idx) => (
    <div
      key={idx}
      style={{
        marginBottom: "10px",
        textAlign: msg.role === "user" ? "right" : "left",
      }}
    >
      <div
        style={{
          display: "inline-block",
          padding: "10px",
          borderRadius: "10px",
          background: msg.role === "user" ? "#3b82f6" : "#1e293b",
          color: "white",
          maxWidth: "70%",
        }}
        
      >
        {chatLoading && (
          <div style={{ color: "gray", marginTop: "10px" }}>
            Thinking...
          </div>
        )}

        {msg.content}
      </div>
    </div>
  ))}
</div>
  <h3>Upload File</h3>

  <input type="file" accept=".txt,.pdf" onChange={handleFileUpload} />

  {fileLoading && <p>Uploading & Processing...</p>}

  <hr />
  <input
    type="text"
    placeholder="Ask something about the meeting..."
    value={question}
    onChange={(e) => setQuestion(e.target.value)}
    style={{
      width: "70%",
      padding: "10px",
      marginRight: "10px",
    }}
  />

  <button onClick={handleAsk}>
    {chatLoading ? "Thinking..." : "Send"}
  </button>
      </div>
      
    );
}

export default App;