import { useState, useRef, useEffect } from "react";
import ProductCard from "./ProductCard";
import { sendMessage } from "../services/api";

export default function ChatBox() {
  const [message, setMessage] = useState("");
  const [chat, setChat] = useState([]);
  const [products, setProducts] = useState([]);
  const [loading, setLoading] = useState(false);

  const chatEndRef = useRef(null);

  // ✅ Auto scroll
  useEffect(() => {
    chatEndRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [chat, loading]);

  const handleSend = async () => {
    if (!message.trim() || loading) return;

    const userMsg = { role: "user", text: message.trim() };

    setChat((prev) => [...prev, userMsg]);
    setMessage("");
    setLoading(true);

    try {
      const res = await sendMessage(message.trim());

      // ✅ Safety check
      if (!res || !res.type) {
        throw new Error("Invalid response");
      }

      if (res.type === "products") {
        setProducts(res.data || []);

        setChat((prev) => [
          ...prev,
          { role: "ai", text: "🛍️ Here are the best products for you:" },
        ]);
      } else {
        setProducts([]);

        setChat((prev) => [
          ...prev,
          { role: "ai", text: res.data || "No response from AI" },
        ]);
      }
    } catch (error) {
      console.error("Error:", error);

      setChat((prev) => [
        ...prev,
        { role: "ai", text: "⚠️ Server error. Try again." },
      ]);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div className="chat-container">

      {/* ===== CHAT AREA ===== */}
      <div className="chat-area">
        {chat.map((msg, index) => (
          <div
            key={index}
            className={msg.role === "user" ? "user-msg" : "ai-msg"}
          >
            {msg.text}
          </div>
        ))}

        {loading && <div className="ai-msg">Typing...</div>}

        {/* ✅ Auto scroll target */}
        <div ref={chatEndRef} />
      </div>

      {/* ===== PRODUCT RESULTS ===== */}
      {products.length > 0 && (
        <div className="product-grid">
          {products.map((p, i) => (
            <ProductCard key={i} product={p} />
          ))}
        </div>
      )}

      {/* ===== INPUT AREA ===== */}
      <div className="input-area">
        <input
          value={message}
          onChange={(e) => setMessage(e.target.value)}
          placeholder="Ask BuyWise (e.g. best phone under 20000)..."
          onKeyDown={(e) => {
            if (e.key === "Enter") handleSend();
          }}
        />

        <button onClick={handleSend} disabled={loading}>
          {loading ? "..." : "Send"}
        </button>
      </div>
    </div>
  );
}