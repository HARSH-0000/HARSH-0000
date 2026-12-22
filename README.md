<a href="https://harsh-sharma-portfolio-rho.vercel.app">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
    <img alt="Model card: harsh-sharma, AI/ML Engineer, Data Scientist, Forward Deployed Engineer. A rotating 3D embedding space of skills in four clusters: Agents, Grounded RAG, Vision and 3D, Data and ML." src="assets/hero-light.svg" width="100%">
  </picture>
</a>

<p align="center">
  <a href="https://harsh-sharma-portfolio-rho.vercel.app"><b>Portfolio</b></a> ·
  <a href="https://www.linkedin.com/in/harsh-sharma4131/"><b>LinkedIn</b></a> ·
  <a href="https://leetcode.com/u/Inferr/"><b>LeetCode</b></a> ·
  <a href="https://medium.com/@harsh.sharma4131"><b>Medium</b></a> ·
  <a href="https://www.instagram.com/its_me_harsh_014/"><b>Instagram</b></a> ·
  <a href="mailto:harsh.sharma4131@gmail.com"><b>Email</b></a>
</p>

I'm a final-year B.Tech AI & ML student in Pune (graduating 2027, CGPA 8.6, GATE qualified). I build AI systems that route before they reason, ground every answer in a source, and get measured before they get a bullet point. Right now I evaluate LLM output for factual accuracy at Mercor, and I'm looking for a **6-month AI/ML or data science internship in 2027**.

## Route your problem

This profile is a working router, the same idea that sits at the front of IRIUM. Describe a problem you have, and a GitHub Action replies within a minute. It tells you which kind of system fits, the closest thing I've built, and the steps I'd take.

<a href="https://github.com/HARSH-0000/HARSH-0000/issues/new?title=route%3A%20&body=Write%20your%20problem%20in%20the%20title%20after%20route%3A%20and%20add%20any%20details%20here.">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/route-button-dark.svg">
    <img alt="Route your problem: open an issue and get a routed plan back" src="assets/route-button-light.svg" width="420">
  </picture>
</a>

For example, try `route: answer customer questions from our product PDFs` or `route: forecast next month's sales from a CSV`.

**Latest queries** · <!--ROUTER-COUNT-->0<!--/ROUTER-COUNT--> routed so far
<!--ROUTER-LOG:START-->
| When | Problem | Routed to | Reply |
|---|---|---|---|
| | no queries yet: be the first | | |
<!--ROUTER-LOG:END-->

<sub>The router is a small keyword model in <a href="router/route.py">router/route.py</a>, with no LLM and no API keys. Your issue and its title are public, so don't share anything private.</sub>

## Run trace · 2023 → 2027

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/trace-dark.svg">
  <img alt="Run trace: B.Tech AI and ML 2023 to 2027; LeetCode 200+ problems; Zidio data scientist intern Aug to Oct 2025; Smart India Hackathon 2025; GATE qualified in third year; IRIUM; Springer paper 2026; more builds in 2026; Mercor LLM evaluator from Nov 2026; AWS WinterHack; internship search in 2027." src="assets/trace-light.svg" width="100%">
</picture>

## Evals

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/evals-dark.svg">
  <img alt="Eval leaderboard: HR Policy CRAG 90% grounded accuracy on a 40-question eval; Vision Router 90%+ accuracy kept across domains and about 230 times smaller adapters; Solvendo 87.88% F1; Brain Tumour MRI 86% test accuracy; Sentiment LSTM 85.65% test accuracy; IRIUM under 10 s complex-query latency; Zidio internship 40% less training time." src="assets/evals-light.svg" width="100%">
</picture>

Each number links back to a system. Open a cluster to inspect it:

<details>
<summary><b>🟢 Agents</b> · systems that plan, call tools, check their own work, and know when not to run the expensive path</summary>
<br>

| Project | What it does | Result |
|---|---|---|
| [**IRIUM**](https://github.com/HARSH-0000/FY_project) | FinTech research assistant. A router sends each question down a simple, verification or full 8-agent research path. Published at a Springer conference in 2026. | **<10 s** complex queries · the full pipeline costs **~12×** the tokens of one agent, so routing pays |
| [**MCP servers**](https://github.com/HARSH-0000/mcp) | Calculator and text tool servers over stdio and Streamable HTTP, a multi-server client, and a Groq tool-calling agent that picks between them. | Dockerised |
| [**Greedy Adventures**](https://github.com/HARSH-0000/greedy_adventures) | Booking assistant for a skydiving operator that can't confirm anything by itself: every request waits for the crew's approval. | Human in the loop |

<sub>LangGraph · FastAPI · Groq · Gemini · Redis · PostgreSQL · Next.js · Docker · AWS EC2</sub>
</details>

<details>
<summary><b>🔵 Grounded RAG</b> · retrieval that would rather say "I don't know" than make something up</summary>
<br>

| Project | What it does | Result |
|---|---|---|
| [**HR Policy CRAG**](https://github.com/HARSH-0000/HR-Enterprise-Policy-Assistant) | Retrieve → grade → rewrite and retry → rerank → generate → verify grounding. Every answer cites policy, page and version. | **90%** on a 40-question eval over 8 policy PDFs |
| [**Satvik Textile**](https://github.com/HARSH-0000/SATEXT) | Site for a B2B textile mill with a guarded assistant. NeMo Guardrails stop prompt injection before the model is called. | **0** tokens spent on blocked prompts |
| [**Medical Chatbot**](https://github.com/HARSH-0000/medical-chatbot) | Corrective RAG over a medical reference book that grades every chunk and checks each draft for hallucination. | Self-correcting graph |
| [**SHL Recommender**](https://github.com/HARSH-0000/SHL-) | Conversational test recommender whose answers are built from catalogue metadata, so names and URLs can't be invented. | Scope guard · evals |
| [**Kubernetes Troubleshooter**](https://github.com/HARSH-0000/imesh-trouble-shooter) | Langflow RAG flow for kubectl troubleshooting that separates evidence from assumptions. | Grounded prompt |

<sub>LangGraph · Pinecone · ChromaDB · Langflow · MiniLM · NeMo Guardrails · React · FastAPI</sub>
</details>

<details>
<summary><b>🩷 Vision & 3D</b> · vision models that stay out of each other's way, and geometry that obeys gravity</summary>
<br>

| Project | What it does | Result |
|---|---|---|
| [**Vision Router**](https://github.com/HARSH-0000/vision-router) | One frozen ViT-Base with a hot-swappable LoRA adapter per domain. A test proves loading adapter B never changes adapter A. | **90%+** accuracy kept · **~230×** smaller per domain |
| [**Image Captioning**](https://github.com/HARSH-0000/image-_captioning) | CNN-LSTM captioner on MS COCO (83K+ images) from my Zidio internship. | **40%** less training time |
| [**Brain Tumour MRI**](https://github.com/HARSH-0000/brain_tumour) | VGG16 transfer learning that sorts MRI scans into glioma, meningioma, pituitary or no tumour. | **86%** on 1,600 test scans |
| [**3D Packing & OBB**](https://github.com/HARSH-0000/obb_project) | Packs 20 items into a 100³ box with no overlaps and full support underneath. | Gravity-safe placement |

<sub>PyTorch · PEFT · ViT · TensorFlow · ResNet-50 · Open3D · GitHub Actions</sub>
</details>

<details>
<summary><b>🟡 Data & ML</b> · recommending, classifying, matching and forecasting</summary>
<br>

| Project | What it does | Result |
|---|---|---|
| [**Solvendo**](https://github.com/HARSH-0000/solvendo) | Matches companies across two 50,000-record registries one-to-one, skipping about 2.5 billion comparisons. | **87.88%** F1 at 97.38% precision |
| [**MCA21 comment sentiment**](https://github.com/HARSH-0000/Sentiment-analysis) | Smart India Hackathon 2025: labels public comments on draft laws, summarises them and pulls keyphrases. | IndicBERT v2 vs TF-IDF baselines |
| [**Clear Air Window**](https://github.com/HARSH-0000/AQ-APP) | AWS WinterHack: tells a cricket captain which Pune ground and slot has the cleanest air, and how sure it is. | Lambda · DynamoDB · Amplify |
| [**Movie Recommender**](https://github.com/HARSH-0000/movie_recommendation) | Content-based recommender over TMDB 5000 using cosine similarity. | Flask app |
| [**Movie review sentiment**](https://github.com/HARSH-0000/sentiment-analysis-for-movie-revies) | LSTM that classifies reviews as positive or negative. | **85.65%** test accuracy |

<sub>pandas · scikit-learn · RapidFuzz · NLTK · statsmodels · TensorFlow · AWS</sub>
</details>

## On the record

| | |
|---|---|
| 🎓 **GATE qualified** | Cleared in my third year of B.Tech |
| 📄 **Springer 2026** | IRIUM research paper published at a Springer conference |
| 🧩 **200+ LeetCode** | Arrays, strings, trees and dynamic programming |
| 🏁 **Hackathons** | Smart India Hackathon 2025 · AWS WinterHack |
| 💼 **Experience** | Data Scientist Intern, Zidio (2025) · LLM output evaluator, Mercor (now) |

<p align="center"><sub>Want the 3D version? <a href="https://harsh-sharma-portfolio-rho.vercel.app">Walk through my portfolio</a>.</sub></p>
