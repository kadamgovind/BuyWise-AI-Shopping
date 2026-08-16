// services/api.js

const BASE_URL = "http://localhost:8000";

export const sendMessage = async (message) => {
  try {
    const res = await fetch(`${BASE_URL}/chat`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
      },
      body: JSON.stringify({ message }),
    });

    // ❌ API fail check
    if (!res.ok) {
      throw new Error(`Server error: ${res.status}`);
    }

    const data = await res.json();

    console.log("API RESPONSE:", data); // 🔥 debug

    // ✅ Normalize response (IMPORTANT)
    if (data.type && data.data) {
      return data;
    }

    // ✅ अगर backend सिर्फ text भेज रहा
    if (data.reply) {
      return {
        type: "text",
        data: data.reply,
      };
    }

    // fallback
    return {
      type: "text",
      data: "⚠️ Unexpected response from server",
    };

  } catch (error) {
    console.error("API ERROR:", error);

    // ✅ Prevent crash
    return {
      type: "text",
      data: "⚠️ Server error. Try again later.",
    };
  }
};