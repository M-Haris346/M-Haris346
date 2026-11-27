<a href="https://haris-portfolio-theta-topaz.vercel.app">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/header-dark.svg">
    <source media="(prefers-color-scheme: light)" srcset="assets/header-light.svg">
    <img alt="Muhammad Haris Hassan — AI engineer · RAG · agents · MCP security. Karachi, Pakistan, remote." src="assets/header-dark.svg" width="100%">
  </picture>
</a>

<p>
  <a href="https://haris-portfolio-theta-topaz.vercel.app"><img alt="Portfolio" src="https://img.shields.io/badge/portfolio-haris.-4c83d8?style=flat-square&labelColor=0b0d10"></a>
  <a href="https://www.linkedin.com/in/muhammad-haris-hassan-384672291/"><img alt="LinkedIn" src="https://img.shields.io/badge/LinkedIn-muhammad--haris--hassan-4c83d8?style=flat-square&logo=linkedin&logoColor=white&labelColor=0b0d10"></a>
  <img alt="Open to remote work" src="https://img.shields.io/badge/open_to-remote_AI_engineering_work-6fbf97?style=flat-square&labelColor=0b0d10">
  <img alt="Time zone" src="https://img.shields.io/badge/UTC-%2B05:00-aeb8c6?style=flat-square&labelColor=0b0d10">
</p>

I build RAG systems, agents and MCP tooling where the safety property is enforced by the **database or by
deterministic code**, not by the prompt. Every number in my READMEs comes from a stored run you can repeat,
and every README has a limitations section.

**Exited founder:** the verification engine of MediScan+, my medicine-authentication startup, was sold to a
private company. I study for a BS in Artificial Intelligence at DUET Karachi.

### My projects

<table>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/M-Haris346/proveflow">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="assets/card-proveflow-dark.svg">
          <source media="(prefers-color-scheme: light)" srcset="assets/card-proveflow-light.svg">
          <img alt="proveflow: maps MCP tool flows and measures prompt-injection exfiltration in a sandboxed schema twin" src="assets/card-proveflow-dark.svg" width="100%">
        </picture>
      </a>
      <sub>One small paid campaign (n=30, one model) found 0 compromises. That is a lower bound, not a safety result; a positive control shows the pipeline can catch one.</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/M-Haris346/pg-mcp-guard">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="assets/card-pg-mcp-guard-dark.svg">
          <source media="(prefers-color-scheme: light)" srcset="assets/card-pg-mcp-guard-light.svg">
          <img alt="pg-mcp-guard: read-only PostgreSQL MCP server with database-enforced safety" src="assets/card-pg-mcp-guard-dark.svg" width="100%">
        </picture>
      </a>
      <sub>Why it exists: a multi-statement string (<code>COMMIT; DROP …</code>) escaped the read-only transaction of the archived reference Postgres MCP server. <a href="https://youtu.be/3TNNtByp2D8">Demo video</a>.</sub>
    </td>
  </tr>
  <tr>
    <td width="50%" valign="top">
      <a href="https://github.com/M-Haris346/zero-trust-rag">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="assets/card-zero-trust-rag-dark.svg">
          <source media="(prefers-color-scheme: light)" srcset="assets/card-zero-trust-rag-light.svg">
          <img alt="zero-trust-rag: multi-tenant RAG with access control in PostgreSQL Row-Level Security" src="assets/card-zero-trust-rag-dark.svg" width="100%">
        </picture>
      </a>
      <sub>Tests cover a forgotten app filter, prompt-injected documents, and HNSW + RLS returning fewer than k results.</sub>
    </td>
    <td width="50%" valign="top">
      <a href="https://github.com/M-Haris346/aerosense-aqi">
        <picture>
          <source media="(prefers-color-scheme: dark)" srcset="assets/card-aerosense-aqi-dark.svg">
          <source media="(prefers-color-scheme: light)" srcset="assets/card-aerosense-aqi-light.svg">
          <img alt="aerosense-aqi: air-quality forecasting rebuilt after a target-leakage audit" src="assets/card-aerosense-aqi-dark.svg" width="100%">
        </picture>
      </a>
      <sub>Coursework; I led a team of three (Sapna Bai, Nimoon). Five Pakistani cities, synthetic data.</sub>
    </td>
  </tr>
</table>

I build with Claude Code as a pair-programmer: I write the specs, review each phase and run the tests myself.

### Team projects, with my role stated

| Project | What it is | My part |
| --- | --- | --- |
| [Daant Dost](https://github.com/Arfin6900/daant-dost) | Hackathon AI dental-triage app around an interactive 3D mouth | Clinical research and content lead. Teammates wrote the code. |
| [MedSight](https://github.com/ZeeshanAhmed215/End-to-End-Medical-Assistant) | ML course project: five clinical classifiers in one Streamlit app | EDA, data cleaning and training some of the models. The repo is a teammate's. |

### Tools I use

<p>
  <img alt="Python" src="https://img.shields.io/badge/Python-0b0d10?style=flat-square&logo=python&logoColor=4c83d8">
  <img alt="FastAPI" src="https://img.shields.io/badge/FastAPI-0b0d10?style=flat-square&logo=fastapi&logoColor=4c83d8">
  <img alt="PostgreSQL" src="https://img.shields.io/badge/PostgreSQL_·_RLS_·_pgvector-0b0d10?style=flat-square&logo=postgresql&logoColor=4c83d8">
  <img alt="LangGraph" src="https://img.shields.io/badge/LangGraph-0b0d10?style=flat-square&logo=langchain&logoColor=4c83d8">
  <img alt="MCP" src="https://img.shields.io/badge/MCP-0b0d10?style=flat-square&logo=anthropic&logoColor=4c83d8">
  <img alt="Pydantic" src="https://img.shields.io/badge/Pydantic-0b0d10?style=flat-square&logo=pydantic&logoColor=4c83d8">
  <img alt="pytest" src="https://img.shields.io/badge/pytest_+_Hypothesis-0b0d10?style=flat-square&logo=pytest&logoColor=4c83d8">
  <img alt="mypy strict" src="https://img.shields.io/badge/mypy_--strict-0b0d10?style=flat-square&logo=python&logoColor=4c83d8">
  <img alt="Docker" src="https://img.shields.io/badge/Docker-0b0d10?style=flat-square&logo=docker&logoColor=4c83d8">
  <img alt="GitHub Actions" src="https://img.shields.io/badge/GitHub_Actions-0b0d10?style=flat-square&logo=githubactions&logoColor=4c83d8">
  <img alt="Next.js" src="https://img.shields.io/badge/Next.js_+_TypeScript-0b0d10?style=flat-square&logo=nextdotjs&logoColor=4c83d8">
</p>

<sub>Header and cards are hand-written SVGs generated by <a href="build_assets.py"><code>build_assets.py</code></a>: no tracking widgets, no third-party stats.</sub>
