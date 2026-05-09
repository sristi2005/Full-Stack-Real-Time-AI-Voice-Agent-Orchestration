"use client";

import { useEffect, useState } from "react";

interface CallLog {
  id: number;
  vapi_call_id: string;
  status: string;
  transcript: string | null;
  summary: string | null;
  duration_seconds: number;
  created_at: string;
}

export default function Dashboard() {
  const [logs, setLogs] = useState<CallLog[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // In a real app, you would point this to your actual backend URL (e.g. localhost:8000)
    // For now, we fetch from the local python API we built.
    const fetchLogs = async () => {
      try {
        const response = await fetch("http://127.0.0.1:8000/api/logs");
        if (response.ok) {
          const data = await response.json();
          setLogs(data);
        }
      } catch (error) {
        console.error("Failed to fetch logs:", error);
      } finally {
        setLoading(false);
      }
    };

    fetchLogs();
    
    // Poll every 5 seconds for new calls
    const interval = setInterval(fetchLogs, 5000);
    return () => clearInterval(interval);
  }, []);

  return (
    <main className="container">
      <header className="header">
        <h1>Voice AI Communications</h1>
        <p>Real-time analytics and transcripts from your AI Assistant</p>
      </header>

      {loading ? (
        <div className="empty-state glass">
          <h2>Initializing...</h2>
          <p>Connecting to secure backend.</p>
        </div>
      ) : (
        <div className="grid">
          {logs.length === 0 ? (
            <div className="empty-state glass">
              <h2>No calls recorded yet</h2>
              <p>Make a call to your AI assistant. The transcript will appear here automatically.</p>
            </div>
          ) : (
            logs.map((log, index) => (
              <div 
                key={log.id} 
                className="card glass" 
                style={{ animationDelay: `${index * 0.1}s` }}
              >
                <span className="badge">{log.status}</span>
                <h3>Call #{log.id}</h3>
                
                <div className="meta">
                  <span>Duration: {log.duration_seconds}s</span>
                  <span>{new Date(log.created_at).toLocaleString()}</span>
                </div>
                
                <div className="transcript">
                  {log.transcript ? (
                    <p>{log.transcript}</p>
                  ) : (
                    <p style={{ fontStyle: 'italic', color: '#64748b' }}>No transcript available.</p>
                  )}
                </div>
              </div>
            ))
          )}
        </div>
      )}
    </main>
  );
}
