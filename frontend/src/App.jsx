import { useState } from "react";
import "./App.css";

function App() {
  const [review, setReview] = useState("");
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const handleAnalyze = async () => {
    if (!review.trim()) {
      setError("Please enter a review!");
      return;
    }
    setError("");
    setResult(null);
    setLoading(true);

    try {
      const response = await fetch("http://localhost:5000/predict", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ review }),
      });

      const data = await response.json();

      if (data.error) {
        setError(data.error);
      } else {
        setResult(data);
      }
    } catch (err) {
      setError("Cannot connect to server. Make sure Flask is running on port 5000.");
    }

    setLoading(false);
  };

  const handleClear = () => {
    setReview("");
    setResult(null);
    setError("");
  };

  return (
    <div className="app">
      <div className="container">
        {/* Header */}
        <div className="header">
          <h1>🎬 Sentiment Analyzer</h1>
          <p>Paste a movie review and find out if it's Positive or Negative</p>
        </div>

        {/* Input Area */}
        <div className="card">
          <label className="label">Enter Movie Review</label>
          <textarea
            className="textarea"
            rows={6}
            placeholder="e.g. This movie was absolutely fantastic! The acting was brilliant..."
            value={review}
            onChange={(e) => setReview(e.target.value)}
          />
          <div className="char-count">{review.length} characters</div>

          {error && <div className="error">⚠️ {error}</div>}

          <div className="btn-row">
            <button className="btn-primary" onClick={handleAnalyze} disabled={loading}>
              {loading ? "Analyzing..." : "Analyze Sentiment"}
            </button>
            <button className="btn-secondary" onClick={handleClear}>
              Clear
            </button>
          </div>
        </div>

        {/* Result */}
        {result && (
          <div className={`result-card ${result.sentiment === "Positive" ? "positive" : "negative"}`}>
            <div className="result-emoji">
              {result.sentiment === "Positive" ? "😊" : "😞"}
            </div>
            <div className="result-sentiment">{result.sentiment}</div>
            <div className="result-confidence">
              Confidence: <strong>{result.confidence}%</strong>
            </div>
            <div className="confidence-bar">
              <div
                className="confidence-fill"
                style={{ width: `${result.confidence}%` }}
              />
            </div>
          </div>
        )}

        {/* Sample Reviews */}
        <div className="samples">
          <p className="samples-title">Try a sample:</p>
          <div className="sample-btns">
            <button
              className="sample-btn"
              onClick={() => setReview("This movie was absolutely amazing! The storyline kept me hooked throughout and the acting was superb. Definitely a must watch!")}
            >
              Positive Sample
            </button>
            <button
              className="sample-btn"
              onClick={() => setReview("What a waste of time. The plot made no sense, acting was terrible and I fell asleep halfway through.")}
            >
              Negative Sample
            </button>
          </div>
        </div>
      </div>
    </div>
  );
}

export default App;
