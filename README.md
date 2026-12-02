# Grounded or Not

Grounded or Not is a simple tool that checks whether an AI-generated answer is actually supported by a reference document.

AI systems can sometimes generate information that sounds correct but isn't present in the source. This project compares an answer with a reference document and highlights which statements are supported, contradicted, or unsupported.

## How it Works

1. Paste a reference document.
2. Paste an AI-generated answer.
3. Click **Check Grounding**.
4. Review the results, including:
   - Verdict for each claim
   - Supporting evidence
   - Similarity score
   - Missing information from the source

## Why I Built This

I built this project as a take-home assignment focused on evaluating AI-generated content. The goal was to create a lightweight tool that helps identify whether an answer stays grounded in its source material.

## Tech Stack

**Frontend**
- Next.js
- TypeScript
- Tailwind CSS

**Backend**
- FastAPI
- Python

**NLP**
- Sentence Transformers (`sentence-transformers/paraphrase-MiniLM-L3-v2`)

## Running Locally

### Backend

```bash
cd backend
python -m venv .venv
pip install -r requirements.txt
uvicorn app.main:app --reload
```

### Frontend

```bash
cd frontend
npm install
npm run dev
```

## Example

**Reference Document**

Returns are allowed within 30 days.  
Refunds take 5 business days.  
Gift cards cannot be refunded.

**AI Answer**

Returns are allowed within 30 days.  
Refunds take 5 business days.  
Gift cards can be refunded.

**Output**

- SUPPORTED
- SUPPORTED
- CONTRADICTED

## Live Demo

Frontend: https://grounded-wine.vercel.app

Backend: https://grounded-or-not-production.up.railway.app

## Note

The backend may take a little longer on the first request if the hosting service is waking up from an idle state.

## Future Improvements

With more time, I'd improve support for complex claims, strengthen contradiction detection, and add monitoring to better understand and improve the system's performance over time.
