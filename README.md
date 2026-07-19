# The Harness Engineering Series

**Designing, Building, and Operating Production AI Systems**

Author: [Karthikeyan Dhanakotti](https://github.com/KarthikeyanDhanakotti)
License: [MIT](./LICENSE)

---

## What is this series?

Modern AI applications are far more than a prompt sent to a foundation model. They involve **planning, workflow orchestration, memory, context management, retrieval, tool execution, verification, observability, governance, and continuous optimization**. Together these form the **AI Harness** — the runtime system that surrounds the model.

**Harness Engineering** is the emerging discipline of designing, implementing, operating, observing, governing, and continuously improving that runtime. This repository hosts the article series that develops the discipline in depth.

> **The idea in one line: Foundation models provide intelligence. Harnesses provide reliability.**

---

## Articles

| # | Title | Status | Link |
|---|---|---|---|
| **1** | **Harness Engineering 101** — Foundations, definition, runtime stack, principles, EDR, when to use a harness | ✅ **Published** | [Read it →](./articles/part-1-harness-engineering-101/) |
| 2 | **Agentic Harness Engineering** — Design patterns, workflow design, multi-agent collaboration, optimization strategies | 🔜 Coming soon | — |
| 3 | **Enterprise Harness Architecture & Evaluation** — Governance, security, observability, verification, continuous evaluation (RAGAS, ARES, DeepEval) | 🔜 Coming soon | — |

---

## What each article contains

Every part in this series follows the same handbook-style structure:

- **Executive summary** — the core idea in one page
- **Numbered figures** — each with a design brief, Mermaid sketch, and caption
- **Callouts** — 🔬 *Research Insight* · 🧑‍🎓 *Author's Perspective* · ⚠️ *Common Misconception* · ✅ *Key Takeaways*
- **Engineering Decision Records (EDRs)** — architectural choices captured for reuse
- **Anti-patterns & misconceptions** — what to avoid and why
- **References** — a tight, focused bibliography

---

## Repository layout

```
The-Harness-Engineering/
├── README.md                              This file — series landing page
├── LICENSE                                MIT License
├── articles/
│   └── part-1-harness-engineering-101/
│       ├── README.md                      The Part 1 article
│       ├── Harness_Engineering_101.pdf    Publication-ready PDF (with figures)
│       └── diagrams/                      13 exported PNG figures
└── tools/
    └── md_to_html.py                      Markdown → HTML converter (for PDF export)
```

---

## How to build the PDF yourself

Prerequisites: **Python 3.9+**, the `markdown` package, and **Microsoft Edge** (built into Windows 10/11).

```powershell
# 1. Install the one Python dependency (once)
python -m pip install markdown

# 2. Convert markdown to HTML
python tools/md_to_html.py `
  articles/part-1-harness-engineering-101/README.md `
  articles/part-1-harness-engineering-101/build.html

# 3. Convert HTML to PDF using Edge headless
& "C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe" `
  --headless --disable-gpu --no-pdf-header-footer `
  --print-to-pdf="articles/part-1-harness-engineering-101/Harness_Engineering_101.pdf" `
  --virtual-time-budget=8000 `
  "file:///$((Resolve-Path 'articles/part-1-harness-engineering-101/build.html').Path.Replace('\','/').Replace(' ','%20'))"
```

Diagrams can be regenerated from the Mermaid source blocks via [mermaid.ink](https://mermaid.ink) or the [Mermaid Live Editor](https://mermaid.live).

---

## Contributing

Feedback, corrections, and case studies are welcome. Open an issue or a pull request.

The intent is to build a body of work that remains useful even as AI frameworks evolve, by focusing on enduring engineering principles rather than framework-specific tutorials.
