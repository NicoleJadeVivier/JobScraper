import { useEffect, useState } from "react";
import "./App.css";

const API_BASE = "http://127.0.0.1:8000";

function App() {
  const [jobs, setJobs] = useState([]);
  const [loading, setLoading] = useState(true);
  const [scraping, setScraping] = useState(false);
  const [error, setError] = useState("");
  const [search, setSearch] = useState("");

  async function fetchJobs() {
    try {
      setLoading(true);
      setError("");

      const response = await fetch(`${API_BASE}/jobs`);
      if (!response.ok) {
        throw new Error("Failed to fetch jobs");
      }

      const data = await response.json();
      setJobs(data);
    } catch (err) {
      setError(err.message || "Something went wrong");
    } finally {
      setLoading(false);
    }
  }

  async function handleScrape() {
    try {
      setScraping(true);
      setError("");

      const response = await fetch(`${API_BASE}/scrape`, {
        method: "POST",
      });

      if (!response.ok) {
        throw new Error("Failed to scrape jobs");
      }

      await response.json();
      await fetchJobs();
    } catch (err) {
      setError(err.message || "Something went wrong");
    } finally {
      setScraping(false);
    }
  }

  useEffect(() => {
    fetchJobs();
  }, []);

  const filteredJobs = jobs.filter((job) => {
    const q = search.toLowerCase();
    return (
      job.title.toLowerCase().includes(q) ||
      job.company.toLowerCase().includes(q) ||
      (job.location || "").toLowerCase().includes(q)
    );
  });

  return (
    <div className="app">
      <header className="header">
        <h1>Job Scraper</h1>
        <p>Jobs from your FastAPI backend</p>
      </header>

      <div className="controls">
        <input
          type="text"
          placeholder="Search by title, company, or location"
          value={search}
          onChange={(e) => setSearch(e.target.value)}
        />
        <button onClick={handleScrape} disabled={scraping}>
          {scraping ? "Scraping..." : "Scrape Jobs"}
        </button>
        <button onClick={fetchJobs} disabled={loading}>
          Refresh
        </button>
      </div>

      {error && <p className="error">{error}</p>}

      {loading ? (
        <p>Loading jobs...</p>
      ) : (
        <div className="jobs-grid">
          {filteredJobs.length === 0 ? (
            <p>No jobs found.</p>
          ) : (
            filteredJobs.map((job) => (
              <div key={job.id} className="job-card">
                <h2>{job.title}</h2>
                <p><strong>Company:</strong> {job.company}</p>
                <p><strong>Location:</strong> {job.location || "N/A"}</p>
                <p><strong>Source:</strong> {job.source || "N/A"}</p>
                {job.link ? (
                  <a href={job.link} target="_blank" rel="noreferrer">
                    View job
                  </a>
                ) : (
                  <span>No link available</span>
                )}
              </div>
            ))
          )}
        </div>
      )}
    </div>
  );
}

export default App;