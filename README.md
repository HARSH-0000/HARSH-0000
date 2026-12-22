<a href="https://harsh-sharma-portfolio-rho.vercel.app">
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/hero-dark.svg">
    <img alt="Hi, I'm Harsh. I ship measured AI systems as a Data Scientist, AI/ML Engineer and Forward Deployed Engineer. Four doors open one after another." src="assets/hero-light.svg" width="100%">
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

Final-year B.Tech student in AI & ML in Pune (graduating 2027, CGPA 8.6, GATE qualified). I build AI systems that route before they reason, ground every answer in a source, and get measured before they get a bullet point. Right now I evaluate LLM output for factual accuracy at Mercor, and I'm looking for a **6-month AI/ML or data science internship in 2027**.

## Pick a door

Every system I build starts behind one of these. Click a door to walk in.

<p align="center">
  <a href="#door-01--agents"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/door-01-dark.svg"><img alt="Door 01: Agents" src="assets/door-01-light.svg" width="24%"></picture></a>
  <a href="#door-02--grounded-rag"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/door-02-dark.svg"><img alt="Door 02: Grounded RAG" src="assets/door-02-light.svg" width="24%"></picture></a>
  <a href="#door-03--vision--3d"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/door-03-dark.svg"><img alt="Door 03: Vision and 3D" src="assets/door-03-light.svg" width="24%"></picture></a>
  <a href="#door-04--data--ml"><picture><source media="(prefers-color-scheme: dark)" srcset="assets/door-04-dark.svg"><img alt="Door 04: Data and ML" src="assets/door-04-light.svg" width="24%"></picture></a>
</p>

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/receipts-dark.svg">
  <img alt="Results: under 10 s complex-query latency (IRIUM); 90% on a 40-question eval (HR Policy CRAG); about 230 times smaller per domain (Vision Router); 87.88% F1 (Solvendo); 40% less training time (Zidio); 86% test accuracy (Brain Tumour MRI); 200+ LeetCode problems; IRIUM paper at a 2026 Springer conference." src="assets/receipts-light.svg" width="100%">
</picture>

### Door 01 · Agents

<details>
<summary><b>Walk in:</b> systems that plan, call tools, check their own work, and know when not to run the expensive path.</summary>
<br>

| Project | What it does | Proof |
|---|---|---|
| [**IRIUM**](https://github.com/HARSH-0000/FY_project) | FinTech research assistant. A router sends each question down a simple, verification or full 8-agent research path, so a definition never pays for the whole graph. Published at a Springer conference in 2026. | **<10 s** complex queries · full pipeline costs **~12×** the tokens of one agent, so routing pays |
| [**MCP servers**](https://github.com/HARSH-0000/mcp) | Calculator and text tool servers over stdio and Streamable HTTP, a multi-server client, and a Groq tool-calling agent that picks between them. | Dockerised |
| [**Greedy Adventures**](https://github.com/HARSH-0000/greedy_adventures) | Booking assistant for a skydiving operator that can't confirm anything by itself: every request waits for the crew's approval. | Human in the loop · Zod validation |

<sub>LangGraph · FastAPI · Groq · Gemini · Redis · PostgreSQL · Next.js · Docker · AWS EC2</sub>
</details>

### Door 02 · Grounded RAG

<details>
<summary><b>Walk in:</b> retrieval that would rather say "I don't know" than make something up, with citations you can check.</summary>
<br>

| Project | What it does | Proof |
|---|---|---|
| [**HR Policy CRAG**](https://github.com/HARSH-0000/HR-Enterprise-Policy-Assistant) | Retrieve → grade → rewrite and retry → rerank → generate → verify grounding. Unsupported answers fall back to "ask HR", and every answer cites policy, page and version. | **90%** on a 40-question eval over 8 policy PDFs |
| [**Satvik Textile**](https://github.com/HARSH-0000/SATEXT) | Live site for a B2B textile mill with a guarded assistant. NeMo Guardrails stop prompt injection and secret leaks before the model is called. | **0** tokens spent on blocked prompts |
| [**Medical Chatbot**](https://github.com/HARSH-0000/medical-chatbot) | Corrective RAG over a medical reference book. Grades every chunk, rewrites the query when nothing relevant comes back, and checks each draft for hallucination. | Self-correcting graph |
| [**SHL Recommender**](https://github.com/HARSH-0000/SHL-) | Conversational test recommender. Answers are built from catalogue metadata, not the LLM, so names and URLs can't be invented. | Scope guard · evals |
| [**Kubernetes Troubleshooter**](https://github.com/HARSH-0000/imesh-trouble-shooter) | Langflow RAG flow for kubectl troubleshooting that separates evidence from assumptions. | Grounded prompt |

<sub>LangGraph · Pinecone · ChromaDB · Langflow · MiniLM · NeMo Guardrails · React · FastAPI</sub>
</details>

### Door 03 · Vision & 3D

<details>
<summary><b>Walk in:</b> fine-tuned vision models that stay out of each other's way, and geometry that has to obey gravity.</summary>
<br>

| Project | What it does | Proof |
|---|---|---|
| [**Vision Router**](https://github.com/HARSH-0000/vision-router) | One frozen ViT-Base with a hot-swappable LoRA adapter per visual domain. An isolation test proves loading adapter B never changes adapter A. | **90%+** accuracy kept · **~230×** smaller per domain |
| [**Image Captioning**](https://github.com/HARSH-0000/image-_captioning) | CNN-LSTM captioner on MS COCO (83K+ images) from my Zidio internship, with a Gradio demo. | **40%** less training time |
| [**Brain Tumour MRI**](https://github.com/HARSH-0000/brain_tumour) | VGG16 transfer learning that sorts MRI scans into glioma, meningioma, pituitary or no tumour. | **86%** on 1,600 test scans |
| [**3D Packing & OBB**](https://github.com/HARSH-0000/obb_project) | Packs 20 items into a 100³ box with no overlaps and full support underneath, plus oriented bounding boxes for meshes. | Gravity-safe placement |

<sub>PyTorch · PEFT · ViT · TensorFlow · ResNet-50 · Open3D · GitHub Actions</sub>
</details>

### Door 04 · Data & ML

<details>
<summary><b>Walk in:</b> recommending, classifying, matching and measuring: the classic ML under the other three doors.</summary>
<br>

| Project | What it does | Proof |
|---|---|---|
| [**Solvendo**](https://github.com/HARSH-0000/solvendo) | Matches companies across two 50,000-record registries one-to-one. Blocking skips about 2.5 billion comparisons. | **87.88%** F1 at 97.38% precision |
| [**MCA21 comment sentiment**](https://github.com/HARSH-0000/Sentiment-analysis) | SIH 2025: labels public comments on draft laws, summarises them and pulls keyphrases, with IndicBERT v2 against TF-IDF baselines. | Smart India Hackathon |
| [**Clear Air Window**](https://github.com/HARSH-0000/AQ-APP) | AWS WinterHack: tells a cricket captain which Pune ground and slot has the cleanest air, and how sure it is. | Lambda · DynamoDB · Amplify |
| [**Movie Recommender**](https://github.com/HARSH-0000/movie_recommendation) | Content-based recommender over TMDB 5000 with cosine similarity on stemmed tag vectors. | Flask app |
| [**Movie review sentiment**](https://github.com/HARSH-0000/sentiment-analysis-for-movie-revies) | LSTM that classifies reviews as positive or negative. | **85.65%** test accuracy |

<sub>pandas · scikit-learn · RapidFuzz · NLTK · TensorFlow · AWS</sub>
</details>

## Press a key

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/toolbox-dark.svg">
  <img alt="Toolbox keyboard. Agents: LangGraph, MCP, Groq, Gemini, NeMo Guardrails. Retrieval: RAG, Pinecone, ChromaDB, Redis, BM25. ML: PyTorch, PEFT/LoRA, TensorFlow, scikit-learn, RapidFuzz. Ship: FastAPI, Docker, AWS, React, PostgreSQL." src="assets/toolbox-light.svg" width="100%">
</picture>

Every key is pressed in turn, and the readout shows which projects used it.

## On the record

| | |
|---|---|
| 🎓 **GATE qualified** | Cleared in my third year of B.Tech |
| 📄 **Springer 2026** | IRIUM research paper published at a Springer conference |
| 🧩 **200+ LeetCode** | Arrays, strings, trees and dynamic programming |
| 🏁 **Hackathons** | Smart India Hackathon 2025 · AWS WinterHack |
| 💼 **Experience** | Data Scientist Intern, Zidio (2025) · LLM output evaluator, Mercor (now) |

<br>

<p align="center">
  <a href="https://harsh-sharma-portfolio-rho.vercel.app">
    <picture>
      <source media="(prefers-color-scheme: dark)" srcset="assets/cord-dark.svg">
      <img alt="Pull the cord: open the full 3D portfolio" src="assets/cord-light.svg" width="440">
    </picture>
  </a>
</p>
