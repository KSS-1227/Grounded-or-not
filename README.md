Grounded or Not

Grounded or Not is a simple tool that helps check whether an AI-generated answer is actually supported by a reference document.

The idea came from a common problem with AI systems: they sometimes generate information that sounds correct but is not present in the provided source. This project compares an AI answer against a reference document and shows which statements are supported and which are not.

How it works
Enter a reference document.
Enter an AI-generated answer.
Click "Check Grounding".
The application analyzes each statement in the answer and compares it with the reference document.
The result shows:
Whether the statement is supported
Matching evidence from the document
A similarity score
Missing information that may have been left out
Why I built this
This project was built as a take-home assignment focused on evaluating AI-generated content. The goal was to create a simple system that can identify when an answer is grounded in a source document and when it contains unsupported information.

Tech Stack
Frontend:

Next.js
TypeScript
Tailwind CSS
Backend:

FastAPI
Python
AI/NLP:

Sentence Transformers (`sentence-transformers/paraphrase-MiniLM-L3-v2`)

The L3 model retains 384-dimensional sentence embeddings while using 17.4M parameters, compared with 22.7M for the previous L6 model. Its published safetensors weights are 69.6 MB versus 90.9 MB, reducing model transfer and load work for small Render instances.

Running Locally

Backend
cd backend
python -m venv .venv
pip install -r requirements.txt
uvicorn app.main:app --reload

frontend
Shell
cd frontend
npm install
npm run dev

Reference Document:

Plain Text
Returns are allowed within 30 days.
Refunds take 5 business days.
Gift cards cannot be refunded.

AI Answer:

Plain Text
Returns are allowed within 30 days.
Refunds take 5 business days.
Gift cards can be refunded.
 

Output:

Plain Text
SUPPORTED
SUPPORTED
CONTRADICTED

Live Demo-  https://grounded-wine.vercel.app
Backend -https://grounded-or-not.onrender.com
If frontend says failed to fetch plz refresh the backend url as render sleeps after 5 min
