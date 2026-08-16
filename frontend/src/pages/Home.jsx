import ChatBox from "../components/ChatBox";

export default function Home() {
  return (
    <div className="container">
      <h1 className="title">🛍️ BuyWise</h1>
      <p className="subtitle">Smart Shopping Assistant</p>
      <ChatBox />
    </div>
  );
}