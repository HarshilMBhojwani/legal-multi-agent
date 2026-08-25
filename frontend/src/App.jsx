import { useState } from "react";

function App() {
  const [file, setFile] = useState(null);
  const [result, setResult] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");

  const analyzeContract = async () => {
    if (!file) return;

    setLoading(true);
    setError("");
    setResult(null);

    const formData = new FormData();
    formData.append("file", file);

    try {
      const response = await fetch("http://127.0.0.1:8000/review", {
        method: "POST",
        body: formData,
      });

      if (!response.ok) {
        throw new Error("Contract analysis failed.");
      }

      const data = await response.json();
      setResult(data);
    } catch (err) {
      setError(err.message);
    } finally {
      setLoading(false);
    }
  };

  return (
    <div style={{ maxWidth: "900px", margin: "40px auto", padding: "20px" }}>
      <h1>Multi-Agent Contract Review</h1>

      <p>
        Upload a contract to analyze important clauses and potential risks.
      </p>

      <input
        type="file"
        accept=".pdf"
        onChange={(e) => setFile(e.target.files[0])}
      />

      <button
        onClick={analyzeContract}
        disabled={!file || loading}
        style={{ marginLeft: "10px", padding: "8px 16px" }}
      >
        {loading ? "Analyzing..." : "Analyze Contract"}
      </button>

      {file && (
        <p>
          Selected file: <strong>{file.name}</strong>
        </p>
      )}

      {error && <p>{error}</p>}

      {result && (
        <div>
          <hr />

          <h2>Executive Summary</h2>

          <p>{result.report.executive_summary}</p>

          <h3>Risk Overview</h3>

          <p>
            High: {result.report.high_risk_count} | Medium:{" "}
            {result.report.medium_risk_count} | Low:{" "}
            {result.report.low_risk_count}
          </p>

          <h3>Top Concerns</h3>

          <ul>
            {result.report.top_concerns.map((concern, index) => (
              <li key={index}>{concern}</li>
            ))}
          </ul>

          <h2>Clause Review</h2>

          {result.risks.map((risk, index) => {
            const clause = result.clauses[index];

            return (
              <div
                key={index}
                style={{
                  border: "1px solid #ccc",
                  borderRadius: "8px",
                  padding: "16px",
                  marginBottom: "16px",
                }}
              >
                <h3>
                  {clause.clause} — {risk.risk}
                </h3>

                <p>
                  <strong>Found:</strong> {clause.found ? "Yes" : "No"}
                </p>

                <p>
                  <strong>Summary:</strong> {clause.summary}
                </p>

                <p>
                  <strong>Risk Reason:</strong> {risk.reason}
                </p>

                <p>
                  <strong>Recommendation:</strong> {risk.recommendation}
                </p>

                <p>
                  <strong>Page:</strong>{" "}
                  {clause.page !== null ? clause.page : "Not identified"}
                </p>
              </div>
            );
          })}
        </div>
      )}
    </div>
  );
}

export default App;