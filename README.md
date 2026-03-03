# signadot-agentic-demo

A minimal microservices demo built with **Python + FastAPI** to explore how **agentic AI workflows** interact with distributed systems — and why tools like [Signadot](https://www.signadot.com) are critical infrastructure for the AI development era.

## Architecture

Two independent services that communicate over HTTP:

```
┌──────────────────┐        HTTP         ┌──────────────────┐
│   order-service  │ ──────────────────▶ │   user-service   │
│   (port 3002)    │  validates user ID  │   (port 3001)    │
└──────────────────┘                     └──────────────────┘
```

| Service | Responsibility |
|---------|----------------|
| `user-service` | Manages user records. Exposes `GET /users` and `GET /users/{id}` |
| `order-service` | Creates orders. Calls `user-service` to validate the user before persisting |

## Run locally with Docker

```bash
# Clone the repo
git clone https://github.com/YOUR_USERNAME/signadot-agentic-demo.git
cd signadot-agentic-demo

# Start both services
docker compose up --build

# Test user-service
curl http://localhost:3001/users

# Test order-service (creates an order for user u1)
curl -X POST http://localhost:3002/orders \
  -H "Content-Type: application/json" \
  -d '{"userId": "u1", "item": "Keyboard", "quantity": 1}'
```

Interactive API docs (FastAPI built-in):
- user-service: http://localhost:3001/docs
- order-service: http://localhost:3002/docs

## Why this matters for agentic workflows

When an AI agent (like Claude Code) modifies `order-service` — say, refactoring the validation logic — it needs to verify the change doesn't break cross-service communication with `user-service`.

**The problem with traditional staging environments:**
- Spinning up a full staging cluster takes 10–15 minutes
- 100 agents working in parallel = 100 environments needed
- Cost and contention make this impossible at scale

**The Signadot approach:**

Instead of duplicating the entire stack, Signadot creates a lightweight **sandbox** — only the modified service is deployed. Requests route to the sandbox via unique headers; everything else falls back to the shared baseline cluster.

```
Agent modifies order-service
       ↓
Signadot spins up a sandbox (seconds, not minutes)
       ↓
Agent runs integration tests against the sandbox
       ↓
Tests pass → sandbox destroyed → PR ready to merge
```

## Project structure

```
signadot-agentic-demo/
├── user-service/
│   ├── main.py             # FastAPI app — user CRUD
│   ├── requirements.txt
│   └── Dockerfile
├── order-service/
│   ├── main.py             # FastAPI app — order creation + user validation
│   ├── requirements.txt
│   └── Dockerfile
└── docker-compose.yml      # Orchestrates both services locally
```

## Go further

- [Signadot docs](https://www.signadot.com/docs/tutorials/rapid-local-debugging-claude-code) — connect Claude Code to your cluster and route live traffic to your local service

---

Built by [Fidele Dossou](https://github.com/YOUR_USERNAME) — Backend Developer exploring DevOps & AI infrastructure.
