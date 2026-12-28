# Portfolio and interview guide

## Record a 60–90 second demonstration
1. KnowBase: upload the sample policy; ask about critical incidents; open the retrieved citation.
2. AgentFlow: load the example task; run; expand each stage; inspect reviewer limitations.
3. HireLens: compare the sample resume and job description; explain the meaning of match coverage and missing skills.
4. Show the FastAPI /docs page and a terminal running the unit tests.

## Resume-ready project bullets (only after you have run and can explain the work)

**KnowBase — Document Intelligence / RAG**
- Developed a FastAPI document Q&A prototype with PDF/DOCX ingestion, overlapping text chunks, TF-IDF retrieval and traceable source citations.
- Designed an optional LlamaIndex/FAISS embedding backend and Mistral synthesis integration for document-grounded responses. Only describe either as used if you configure and test it yourself.

**AgentFlow — Multi-Agent Workflow**
- Implemented a reproducible four-stage task workflow with planner, researcher, executor and reviewer components, exposing role outputs and a final deliverable.
- Added a local deterministic baseline and an optional Mistral-backed multi-call orchestration path.

**HireLens — Resume Skill Matching**
- Developed a resume/JD comparison tool with synonym-aware skill matching, evidence extraction, gap analysis and personalized practice questions.
- Built a responsive web interface and API validation; explained the limitations of keyword-based coverage instead of claiming employer ATS scores.

## Interview practice

### KnowBase
- How does TF-IDF differ from a neural embedding?
- Why use overlapping chunks? What tradeoffs arise?
- What is cosine similarity? How is FAISS L2 distance different?
- How do you evaluate retrieval relevance?
- What happens if the retrieved passages do not answer the question?
- How could you handle prompt injection in uploaded documents?

### AgentFlow
- Why separate planning, research, execution and review?
- Does each stage really perform a distinct operation in local mode?
- How are stage outputs passed between agents?
- How would you add tools, retries, structured outputs and approval controls?
- Why avoid claiming external research without verified sources?

### HireLens
- How is the coverage score calculated?
- Why can keyword matching disagree with a human recruiter?
- How are aliases and word boundaries handled?
- How would you improve skill extraction without fabricating resume facts?
- Why is this not a hiring prediction or real ATS score?

## GitHub publication checklist
- Make your own local environment and run all tests.
- Review the project code and modify at least one documented feature.
- Do not commit API keys, private resumes, or sensitive files.
- Add your own screenshots and demo video.
- Create a repository, initialize Git, then push using your GitHub account:
  ```bash
  git init
  git add .
  git commit -m "Build applied AI portfolio suite"
  git branch -M main
  git remote add origin https://github.com/YOUR_USERNAME/YOUR_REPO.git
  git push -u origin main
  ```
- In interviews, describe your own contribution and accurately disclose the AI-assisted development if asked.
