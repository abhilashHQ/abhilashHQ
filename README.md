## Hey, I'm Abhilash

AI engineer. I build agents, the evals that show whether they actually work, and the backends they run on.

Right now I'm building **[OrgBrain](https://github.com/abhilashHQ/OrgBrain)**, a company brain you host yourself. It reads your team's Slack, email, tickets and docs and answers with citations. I'm also building **[Pullo](https://github.com/abhilashHQ/pullo)**, a cloud coding agent that takes a chat request and opens a PR, on a fleet that survives crashes and Spot interruptions. Before that I built [CookCode](https://github.com/abhilashHQ/CookCode), a coding agent harness from scratch where every run can be replayed byte for byte, and [Macky](https://heymacky.vercel.app), a voice assistant that lives in the Mac notch.

20, CS student in Hyderabad, looking for internships in applied AI and backend.

[**abhilash24.me**](https://abhilash24.me) · [LinkedIn](https://www.linkedin.com/in/abhilashreddymanda) · [abhilashreddy2429@gmail.com](mailto:abhilashreddy2429@gmail.com)

---

### Building now: OrgBrain

Plug in your company's docs and Slack, bring any AI subscription or API key, and get a teammate that answers from company knowledge with citations, says so when the answer isn't there, and remembers what the team tells it. It runs as a web app, a Slack bot and an MCP server.

Under the hood it's hybrid search in Qdrant over 512K documents (BM25, dense vectors and a Qwen3 reranker), an agent that reads the docs before it answers, a Postgres outbox with a Redis Streams worker so nothing saved gets lost before it's indexed, a Go sync service that pulls Slack, Gmail, Drive and GitHub on leased workers, and a semantic cache for repeat questions. The whole stack comes up with one `docker compose up`.

**81.8 on [EnterpriseRAG-Bench](https://huggingface.co/datasets/onyx-dot-app/EnterpriseRAG-Bench) dev · 512K docs, 1.5M chunks · 280+ tests across Python and Go**

<a href="https://orgbrain-site.vercel.app"><img src="https://raw.githubusercontent.com/abhilashHQ/OrgBrain/main/docs/media/landing.png" alt="OrgBrain answering a question, with a cited confluence runbook open next to the answer" width="720"></a>

[Repo](https://github.com/abhilashHQ/OrgBrain) · [Site](https://orgbrain-site.vercel.app) · [Search quality](https://github.com/abhilashHQ/OrgBrain#search-quality)

---

### What I've built

| Project | What it is |
|---|---|
| [**Pullo**](https://github.com/abhilashHQ/pullo) | A cloud coding agent: ask in chat, it works in a gVisor sandbox and opens a PR. Every model and tool step is journaled in Postgres, so 12/12 turns finished through 33 worker kills. Runs on an autoscaled AWS Spot fleet (140/140 turns survived a real Spot interruption) with a Postgres fair-share scheduler across tenants. ([site](https://pullo-agent.vercel.app)) |
| [**CookCode**](https://github.com/abhilashHQ/CookCode) | A coding agent harness I built from scratch around a replayable event log. Every request the model saw can be rebuilt byte for byte, and runs can be resumed, forked and replayed. 0.80 on a Terminal-Bench 2.0 slice, 1,120 tests, 55 written design decisions. ([site](https://cookcode-gamma.vercel.app)) |
| [**Macky**](https://github.com/abhilashHQ/Macky) | A voice assistant in the Mac notch. Hold a key, say what you want, and it acts across Slack, Gmail, Spotify and your calendar, handing long jobs to background agents. Swift + GPT Realtime + MCP. ([site](https://heymacky.vercel.app), [demo](https://youtu.be/SIRyFt7ISx0)) |
| [**minimi memory harness**](https://github.com/abhilashHQ/minimi-context) | Memory layer that keeps one current version of a fact across WhatsApp, email and calendar. 22/24 correct vs 14/24, reading a quarter of the tokens. |
| [**DeepRead**](https://github.com/abhilashHQ/DeepRead) | Drop in an ML paper, get a plan for implementing it. The Q&A agent checks its own citations and rewrites answers that don't hold up. ([live](https://deep-read-seven.vercel.app)) |
| [**M-RAG**](https://github.com/abhilashHQ/Multimodal-Rag) | RAG over hardware datasheets that reads the figures and tables too. 61.5% on those questions, where text-only got none. |
| [**geo-measure-api**](https://github.com/abhilashHQ/geo-measure-api) | Upload a Shapefile or KML and get accurate per-feature area and length. FastAPI, GDAL, pyproj. |
| [**Anon-chat**](https://github.com/abhilashHQ/Anon-chat) | Anonymous room-based chat on a stateless Node.js WebSocket backend. |

### Open source

<!-- OSS-PR-LIST:START -->
| PR | What it does | Status |
|---|---|---|
| [jenkinsci/resources-ai-chatbot-plugin#657](https://github.com/jenkinsci/resources-ai-chatbot-plugin/pull/657) | fix: shut down the llama stream worker when the app stops | merged |
| [openvinotoolkit/model_server#4959](https://github.com/openvinotoolkit/model_server/pull/4959) | Support instructions in Responses API | open |
| [jenkinsci/user-guide-ai-chatbot-plugin#180](https://github.com/jenkinsci/user-guide-ai-chatbot-plugin/pull/180) | Send failed tests to the agent in the build context | open |
| [jenkinsci/resources-ai-chatbot-plugin#576](https://github.com/jenkinsci/resources-ai-chatbot-plugin/pull/576) | fix: run local llama streaming off the event loop and keep the lock for the whole stream | merged |
| [jenkinsci/user-guide-ai-chatbot-plugin#163](https://github.com/jenkinsci/user-guide-ai-chatbot-plugin/pull/163) | Downgrade Python to 3.14 and hold Renovate below 3.15 | merged |
| [jenkinsci/user-guide-ai-chatbot-plugin#156](https://github.com/jenkinsci/user-guide-ai-chatbot-plugin/pull/156) | Fix ALLOW_ORIGINS quoting in backend/.env.example | merged |
| [jenkinsci/user-guide-ai-chatbot-plugin#143](https://github.com/jenkinsci/user-guide-ai-chatbot-plugin/pull/143) | fix: roll back agent memory on edit, retry and chat delete | open |
| [jenkinsci/resources-ai-chatbot-plugin#550](https://github.com/jenkinsci/resources-ai-chatbot-plugin/pull/550) | Stops the Jenkins AI chatbot from saving LLM failure messages into chat history as real replies, so one provider error doesn't poison every later prompt | merged |
| [strands-agents/harness-sdk#5163](https://github.com/strands-agents/harness-sdk/pull/5163) | Adds a `drop_reasoning` option to BedrockModel so agents that switch models stop replaying reasoning blocks the new model rejects | open |
| [pipecat-ai/pipecat#6024](https://github.com/pipecat-ai/pipecat/pull/6024) | Keeps the OpenAI Realtime receive loop alive and reports connections that died | open |
| [kornia/kornia#5361](https://github.com/kornia/kornia/pull/5361) | Fixes `isinstance` checks in augmentation containers so they compile on torch 2.5.1 | merged |
<!-- OSS-PR-LIST:END -->

**Usually writing:** Python · TypeScript · Go · Swift, plus FastAPI, Postgres, Redis, Qdrant, Docker and AWS.

---

### Latest writing

<!-- BLOG-POST-LIST:START -->
- [Oversight Arena: Training an LLM to Catch the AI Failures That Look Like Successes](https://abhilash24.me/writing/oversight-arena)
- [You Stopped Thinking, Robert. You&#39;re a Prompster Now](https://abhilash24.me/writing/you-stopped-thinking-robert)
<!-- BLOG-POST-LIST:END -->

More at [abhilash24.me/blog](https://abhilash24.me/blog)



Open to internships in applied AI and backend engineering, remote or on-site. If you're building agents, search or eval infra, [email me](mailto:abhilashreddy2429@gmail.com).
