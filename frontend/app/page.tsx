"use client";

import { useState } from "react";
import React from "react";
import { Button } from "../components/ui/button";

type Verdict = "SUPPORTED" | "PARTIALLY_SUPPORTED" | "NOT_SUPPORTED" | "CONTRADICTED";
type ClaimResult = { claim: string; verdict: Verdict; evidence: string | null; score: number };
type CheckResponse = { results: ClaimResult[]; coverage: number; supported_claims: number; unsupported_claims: number; missing_facts: string[] };

const apiUrl = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";

export default function Home() {
  const [reference, setReference] = useState("");
  const [answer, setAnswer] = useState("");
  const [data, setData] = useState<CheckResponse | null>(null);
  const [busy, setBusy] = useState(false);
  const [error, setError] = useState("");

  async function checkGrounding(): Promise<void> {
    setError("");
    setData(null);
    if (!reference.trim() || !answer.trim()) {
      setError("Add both a reference document and an answer to check.");
      return;
    }
    setBusy(true);
    try {
      const response = await fetch(`${apiUrl}/api/check`, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ reference, answer }),
      });
      if (!response.ok) {
        const body = await response.json().catch(() => null) as { detail?: string } | null;
        throw new Error(body?.detail ?? `Request failed (${response.status})`);
      }
      setData(await response.json() as CheckResponse);
    } catch (cause) {
      setError(cause instanceof Error ? cause.message : "Unable to reach the grounding service.");
    } finally {
      setBusy(false);
    }
  }

  async function copyResults(): Promise<void> {
    if (data) await navigator.clipboard.writeText(JSON.stringify(data, null, 2));
  }

  return (
    <main className="shell">
      <header className="topbar">
        <div className="brand"><span className="brand-icon">✓</span> Grounded or Not</div>
        <span className="pill">LOCAL SEMANTIC CHECK</span>
      </header>
      <section className="hero">
        <div className="eyebrow">Evidence before confidence</div>
        <h1>Is your answer <span>grounded?</span></h1>
        <p>Compare generated claims against a source document, one sentence at a time.</p>
      </section>
      <section className="grid" aria-label="Grounding inputs">
        <div className="panel">
          <div className="panel-head"><span className="panel-title">Reference document</span><span className="panel-sub">SOURCE OF TRUTH</span></div>
          <textarea aria-label="Reference document" value={reference} onChange={(event) => setReference(event.target.value)} placeholder="Paste the source text you want to verify against…" />
        </div>
        <div className="panel">
          <div className="panel-head"><span className="panel-title">Answer to verify</span><span className="panel-sub">GENERATED RESPONSE</span></div>
          <textarea aria-label="Answer to verify" value={answer} onChange={(event) => setAnswer(event.target.value)} placeholder="Paste the AI-generated answer here…" />
        </div>
      </section>
      <div className="actions"><Button className="primary" onClick={checkGrounding} disabled={busy}>{busy ? "Checking claims…" : "Check Grounding  →"}</Button></div>
      {error && <div className="error" role="alert">{error}</div>}
      {data && <section className="results" aria-live="polite">
        <div className="results-top"><h2>Claim analysis</h2><Button className="secondary" onClick={copyResults}>Copy JSON</Button></div>
        <div className="panel">
          <div className="summary"><span>Coverage <strong>{data.coverage}%</strong></span><span>Supported <strong>{data.supported_claims}</strong></span><span>Unsupported <strong>{data.unsupported_claims}</strong></span><span>Missing facts <strong>{data.missing_facts.length}</strong></span></div>
          {data.results.map((item, index) => <article className="claim" key={`${item.claim}-${index}`}>
            <div className="claim-head"><div className="claim-text">{item.claim}</div><span className={`badge ${item.verdict}`}>{item.verdict.replaceAll("_", " ")}</span></div>
            <div className="evidence"><span className="evidence-label">Best matching evidence</span>{item.evidence ?? "No reference evidence found."}</div>
            <div className="score">Semantic similarity · {item.score.toFixed(2)}</div>
          </article>)}
          {data.missing_facts.length > 0 && <div className="missing"><strong>Facts not mentioned in the answer</strong>{data.missing_facts.map((fact) => <div key={fact}>· {fact}</div>)}</div>}
          {data.results.length === 0 && <div className="empty">No claims were found in the answer.</div>}
        </div>
      </section>}
      <footer className="panel-sub" style={{ textAlign: "center", paddingBottom: 24 }}>Runs against a local sentence-transformer model. Text is processed by your configured API.</footer>
    </main>
  );
}

