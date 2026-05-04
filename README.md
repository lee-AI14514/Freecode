# FreeCode

An AI-powered coding assistant platform with a chat interface and local system tool execution. FreeCode connects a large language model (LLM) to your local filesystem, enabling the AI to read, write, and edit files, execute commands, and leverage reusable "Skills" — all through a web UI or CLI.

## Features

- **AI Chat with Tool Use** — The AI can autonomously execute PowerShell commands and manipulate files on your Windows machine. Results are fed back to the AI for iterative task completion.
- **Skill System** — Extensible skills (markdown + scripts) that teach the AI new capabilities. Built-in skills include reading file ranges, writing files, and advanced editing with regex and backups.
- **Multi-Agent Support** — Each agent has its own workspace, long-term memory (`MEMORY.md`), and role definition (`AGENTS.md`). Switch between agents with different personas.
- **Conversation Management** — Create, switch, and delete named conversations, each tied to an agent.
- **Model Configuration UI** — Visual JSON tree editor to manage multiple LLM endpoints (base URL, API key, model name).
- **Agents Configuration UI** — Visual editor for managing agent definitions.
- **Markdown Rendering** — All AI responses rendered as sanitized Markdown in the chat UI.
- **WebSocket Reconnection** — Auto-reconnects with exponential backoff on connection loss.
- **CLI Mode** — Terminal-based chat interface without the web UI.

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Frontend | Vue 3 (Composition API), Vue CLI 5, `marked` + `DOMPurify` |
| Backend | Python 3.12, FastAPI, Uvicorn, WebSocket |
| AI/LLM | OpenAI-compatible API client (configurable base URL / model) |
| Package Managers | pnpm (frontend), uv (backend) |
| Linting | ESLint + eslint-plugin-vue (frontend), Ruff (backend) |

## Getting Started

### Prerequisites

- Python 3.12+
- Node.js 18+
- pnpm (recommended) or npm

### Backend Setup

```bash
cd backend
uv venv .venv
.venv\Scripts\activate
uv sync
```

### Frontend Setup

```bash
cd frontend
pnpm install
```

### Configuration

1. **Edit `backend/model.json`** — Add your LLM endpoint(s):
   ```json
   {
     "default": {
       "base_url": "https://api.openai.com/v1",
       "chat_model": "gpt-4",
       "api_key": "sk-..."
     }
   }
   ```
2. **Edit `backend/agents.json`** — Map agent names to models.
3. Agent workspaces (`workspace-{name}/`) are created automatically on first use.

### Running

Start the backend:

```bash
cd backend
.venv\Scripts\activate
python main.py
# Server starts at http://localhost:8000
```

Start the frontend (in a separate terminal):

```bash
cd frontend
pnpm serve
# Opens at http://localhost:8080
```

### CLI Mode (no web UI)

```bash
cd backend
.venv\Scripts\activate
python src/main.py
```

## Project Structure

```
FreeCode/
├── backend/                       # Python FastAPI server
│   ├── main.py                    # Entry point (uvicorn)
│   ├── model.json                 # LLM endpoint configs
│   ├── agents.json                # Agent definitions
│   ├── conversation.json          # Chat history
│   ├── src/
│   │   ├── server.py              # FastAPI app, WebSocket handler
│   │   ├── helpers.py             # LLM client, prompt building, command execution
│   │   ├── tool.py                # Skill loader CLI tool
│   │   └── main.py                # CLI chat mode
│   ├── PublicSkill/               # Built-in skills
│   │   ├── read/                  # read-file-partial
│   │   ├── write/                 # file-writer
│   │   └── edit/                  # edit-file-tool
│   └── workspace-{name}/          # Agent workspaces (gitignored)
│       ├── AGENTS.md
│       └── MEMORY.md
├── frontend/                      # Vue 3 SPA
│   ├── src/
│   │   ├── App.vue                # Root component
│   │   ├── components/
│   │   │   └── JsonNode.vue       # JSON tree editor
│   │   └── assets/
│   └── public/
└── README.md
```

## Adding an Agent

Use `backend/src/helpers.py` to create a new agent with workspace, `AGENTS.md`, `MEMORY.md`, and `agents.json` entry:

```bash
cd backend
uv run src/helpers.py
# Enter your agent's name: my-agent
# Enter your agent use model: default
```

## Available Scripts

### Frontend

| Command | Description |
|---------|-------------|
| `pnpm serve` | Start dev server with hot-reload on `localhost:8080` |
| `pnpm build` | Production build to `dist/` |
| `pnpm lint` | Run ESLint |

### Backend

| Command | Description |
|---------|-------------|
| `python main.py` | Start FastAPI server with auto-reload |
| `python src/main.py` | Run CLI chat mode |

## Developing Skills

Skills are placed in `backend/PublicSkill/`. Each skill is a folder containing:

- `SKILL.md` — Instructions with YAML frontmatter (name, description) and Markdown body teaching the AI how to use the tool.
- `scripts/` — Optional helper scripts callable by the AI.
- `references/` — Optional reference files.

The AI automatically discovers available skills at startup.

## License

MIT
