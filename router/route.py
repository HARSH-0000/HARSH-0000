"""Route a visitor's problem to the kind of system I'd build for it.

Runs in GitHub Actions when someone opens an issue titled "route: ...".
It is a small, deterministic keyword router (no LLM, no API keys): it scores
the text against four paths, picks the best one, replies on the issue and logs
the query in README.md. Standard library only.

Usage: python router/route.py <event.json> <README.md> <comment-out.md>
       python router/route.py --demo "my problem text"
"""
import json
import math
import re
import sys
from datetime import datetime, timezone

GH = "https://github.com/HARSH-0000/"

PATHS = {
    "agents": {
        "name": "Agents",
        "keywords": {
            "agent": 3, "agents": 3, "agentic": 3, "multi-agent": 3, "tool": 2, "tools": 2, "workflow": 2,
            "automate": 2, "automation": 2, "orchestrate": 2, "planner": 2, "plan": 1, "mcp": 3, "langgraph": 3,
            "langchain": 2, "assistant": 1, "booking": 2, "research": 2, "approval": 2, "human-in-the-loop": 3,
            "copilot": 2, "autonomous": 2, "api": 1, "integrate": 1, "integration": 1, "router": 2, "routing": 2,
            "finance": 2, "fintech": 3, "investment": 2, "stock": 1, "report": 1,
        },
        "project": ("IRIUM", GH + "FY_project", "routes each question to a cheap, verification or full 8-agent path; <10 s complex queries"),
        "also": [("MCP servers", GH + "mcp"), ("Greedy Adventures", GH + "greedy_adventures")],
        "plan": [
            "Write down the jobs the agent must do and which ones need a human sign-off.",
            "Add a router first, so easy requests never pay for the full multi-agent graph.",
            "Give each tool a strict schema and test it alone before the graph uses it.",
            "Measure latency, token cost and task success on a fixed set of real requests.",
        ],
    },
    "rag": {
        "name": "Grounded RAG",
        "keywords": {
            "rag": 3, "retrieval": 3, "retrieve": 2, "document": 2, "documents": 2, "pdf": 3, "pdfs": 3,
            "search": 2, "chatbot": 2, "chat": 1, "knowledge": 2, "policy": 2, "policies": 2, "citation": 3,
            "citations": 3, "cite": 2, "hallucination": 3, "hallucinate": 3, "grounded": 3, "faq": 2, "question": 1,
            "questions": 1, "answer": 1, "answers": 1, "support": 2, "handbook": 2, "manual": 2, "docs": 2,
            "legal": 2, "contract": 2, "contracts": 2, "hr": 2, "medical": 2, "vector": 2, "embedding": 2,
            "embeddings": 2, "guardrails": 3, "injection": 2, "recommend": 1,
        },
        "project": ("HR Policy CRAG", GH + "HR-Enterprise-Policy-Assistant", "retrieve, grade, rewrite, rerank, verify; 90% on a 40-question eval"),
        "also": [("Satvik Textile", GH + "SATEXT"), ("Medical Chatbot", GH + "medical-chatbot")],
        "plan": [
            "Collect the approved sources and write 30-50 real questions with known answers first.",
            "Retrieve, grade each chunk, and rewrite the query when nothing relevant comes back.",
            "Make every answer cite its source, and fall back to 'I don't know' when it can't.",
            "Track grounded-answer accuracy on the question set after every change.",
        ],
    },
    "vision": {
        "name": "Vision & 3D",
        "keywords": {
            "image": 3, "images": 3, "photo": 2, "photos": 2, "vision": 3, "video": 2, "camera": 2, "ocr": 3,
            "scan": 2, "scans": 2, "mri": 3, "x-ray": 3, "xray": 3, "medical imaging": 3, "detect": 2,
            "detection": 2, "segmentation": 3, "caption": 3, "captioning": 3, "plate": 2, "3d": 3, "mesh": 3,
            "point cloud": 3, "packing": 2, "geometry": 2, "lora": 2, "fine-tune": 2, "finetune": 2, "vit": 3,
            "cnn": 2, "classify": 1, "visual": 2, "satellite": 2, "drone": 2, "face": 2,
        },
        "project": ("Vision Router", GH + "vision-router", "one frozen ViT with a LoRA adapter per domain; ~230x smaller per domain"),
        "also": [("Brain Tumour MRI", GH + "brain_tumour"), ("3D Packing & OBB", GH + "obb_project")],
        "plan": [
            "Label a small, honest test set from the real camera or scanner before training.",
            "Start from a pretrained backbone and fine-tune adapters instead of the whole model.",
            "Check accuracy per class, not just overall, and look at the mistakes.",
            "Serve it behind an API with the model size and latency written down.",
        ],
    },
    "data": {
        "name": "Data & ML",
        "keywords": {
            "data": 2, "dataset": 2, "predict": 3, "prediction": 3, "forecast": 3, "forecasting": 3,
            "time series": 3, "recommend": 2, "recommendation": 3, "recommender": 3, "match": 2, "matching": 3,
            "dedupe": 3, "duplicate": 3, "duplicates": 3, "entity": 2, "sentiment": 3, "classification": 2,
            "regression": 3, "churn": 3, "fraud": 3, "anomaly": 3, "analytics": 2, "dashboard": 2, "sql": 2,
            "tabular": 3, "csv": 2, "excel": 2, "sales": 2, "price": 2, "pricing": 2, "demand": 2, "air quality": 3,
            "aqi": 3, "pollution": 2, "customers": 1, "survey": 2, "reviews": 2, "comments": 2, "statistics": 2,
        },
        "project": ("Solvendo", GH + "solvendo", "matches 50,000 x 50,000 records one-to-one at 87.88% F1"),
        "also": [("Clear Air Window", GH + "AQ-APP"), ("Movie Recommender", GH + "movie_recommendation")],
        "plan": [
            "Look at the data first: missing values, duplicates, leakage, and what 'right' means.",
            "Build a simple baseline and a fixed evaluation split before anything fancy.",
            "Improve the model only where the error analysis says it is losing.",
            "Ship it with the metric, its uncertainty and a way to monitor drift.",
        ],
    },
}

HINT = "Write your problem in the title after route: and add any details here."
LOG_START, LOG_END = "<!--ROUTER-LOG:START-->", "<!--ROUTER-LOG:END-->"
COUNT_RE = re.compile(r"<!--ROUTER-COUNT-->(\d+)<!--/ROUTER-COUNT-->")


def clean(text, limit=None):
    """Make visitor text safe to print in Markdown: one line, no HTML, links, mentions or table pipes."""
    text = re.sub(r"https?://\S+", "[link]", text or "")
    text = re.sub(r"[<>|`*_~\[\]#\\]", " ", text)
    text = text.replace("@", "@\u200b")  # never ping anyone
    text = re.sub(r"\s+", " ", text).strip()
    if limit and len(text) > limit:
        text = text[: limit - 1].rstrip() + "…"
    return text


def score(text):
    t = " " + re.sub(r"[^a-z0-9\- ]+", " ", text.lower()) + " "
    raw = {}
    for key, path in PATHS.items():
        s = 0.0
        for kw, w in path["keywords"].items():
            hits = t.count(" " + kw + " ") + (t.count(" " + kw + "s ") if " " not in kw else 0)
            s += w * min(hits, 3)
        raw[key] = s
    top = max(raw.values())
    if top == 0:
        return None, raw, {}
    exp = {k: math.exp((v - top) / 2.0) for k, v in raw.items()}
    z = sum(exp.values())
    probs = {k: v / z for k, v in exp.items()}
    best = max(probs, key=probs.get)
    return best, raw, probs


def comment(problem, best, probs):
    if best is None:
        return (
            "Thanks for trying the router! I couldn't match this to one of my four paths "
            "(Agents, Grounded RAG, Vision & 3D, Data & ML). Try describing the input you have and the "
            "output you want, for example: `route: answer customer questions from our product PDFs`.\n\n"
            "Or just email me: harsh.sharma4131@gmail.com"
        )
    p = PATHS[best]
    name, url, why = p["project"]
    bars = "\n".join(
        f"| {PATHS[k]['name']} | `{'█' * round(v * 20):<20}` {v:.0%} |"
        for k, v in sorted(probs.items(), key=lambda kv: -kv[1])
    )
    steps = "\n".join(f"{i}. {s}" for i, s in enumerate(p["plan"], 1))
    also = " · ".join(f"[{n}]({u})" for n, u in p["also"])
    return f"""### Routed to **{p['name']}** ({probs[best]:.0%} confidence)

> {clean(problem, 300)}

| Path | Score |
|---|---|
{bars}

**Closest thing I've built:** [{name}]({url}): {why}.
Related: {also}

**How I'd approach it**
{steps}

Want to build it together? Email me at harsh.sharma4131@gmail.com or message me on [LinkedIn](https://www.linkedin.com/in/harsh-sharma4131/).

<sub>This reply came from a small keyword router in [router/route.py](https://github.com/HARSH-0000/HARSH-0000/blob/main/router/route.py) running in GitHub Actions. No LLM, no data kept beyond the public log on my profile.</sub>
"""


def update_readme(readme, problem, best, probs, number):
    start, end = readme.index(LOG_START) + len(LOG_START), readme.index(LOG_END)
    rows = [r for r in readme[start:end].strip().splitlines() if r.startswith("| ") and not r.startswith("| When") and not r.startswith("|---")]
    rows = [r for r in rows if "no queries yet" not in r]
    when = datetime.now(timezone.utc).strftime("%d %b %Y")
    route = f"**{PATHS[best]['name']}** {probs[best]:.0%}" if best else "no match"
    rows.insert(0, f"| {when} | {clean(problem, 70)} | {route} | [#{number}](https://github.com/HARSH-0000/HARSH-0000/issues/{number}) |")
    table = "\n| When | Problem | Routed to | Reply |\n|---|---|---|---|\n" + "\n".join(rows[:5]) + "\n"
    readme = readme[:start] + table + readme[end:]
    m = COUNT_RE.search(readme)
    if m:
        readme = readme[: m.start(1)] + str(int(m.group(1)) + 1) + readme[m.end(1):]
    return readme


def main():
    if len(sys.argv) >= 3 and sys.argv[1] == "--demo":
        text = " ".join(sys.argv[2:])
        best, raw, probs = score(text)
        print(raw)
        print(comment(text, best, probs))
        return
    event_path, readme_path, out_path = sys.argv[1:4]
    event = json.load(open(event_path, encoding="utf-8"))
    issue = event["issue"]
    title = issue.get("title") or ""
    problem = title.split(":", 1)[1] if ":" in title else title
    body = issue.get("body") or ""
    body = body.replace(HINT, "")
    problem = (problem + " " + body).strip()
    best, _, probs = score(problem)
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(comment(problem, best, probs))
    readme = open(readme_path, encoding="utf-8").read()
    with open(readme_path, "w", encoding="utf-8", newline="\n") as f:
        f.write(update_readme(readme, problem, best, probs, issue["number"]))


if __name__ == "__main__":
    main()
