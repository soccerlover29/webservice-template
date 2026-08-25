# Webservice Template

Minimal starting point for a webservice: FastAPI backend, SvelteKit (Vite) + Tailwind CSS
frontend, MySQL, and MinIO — all wired together with Docker Compose.

See `AGENTS.md` for the stack contract if you're pointing an AI agent at this repo.

## Starting a new project from this template

Click **"Use this template"** at the top of this repo's GitHub page (not "Fork"). That
creates a brand-new repository under your own account with a single initial commit and
**no git history or remote connection back to this repo** — so there is no way for work you
do in your new project to end up pushed here, even by accident.

`git clone`-ing this repo directly works too, but then immediately point it at your own new
remote before committing anything:

```bash
git remote remove origin
git remote add origin <your-new-repo-url>
```

`main` on *this* repo is branch-protected (PRs only, no direct or force pushes, applies even
to the owner) specifically so a stray `git push` from a project cloned this way gets rejected
by GitHub instead of landing here.

## Quick start

```bash
./start.sh
```

This finds a free host port for each service (starting at the defaults below and
incrementing until one is open), writes them to `.env`, builds, starts everything, and
prints the URLs it landed on before attaching to the logs.

If you'd rather run Compose directly (e.g. in CI), that still works, just without the
automatic port fallback — ports come from `.env` (defaults: 3000/8000/3306/9000/9001):

```bash
cp .env.example .env
docker compose up --build
```

- Frontend: http://localhost:3000
- Backend + Swagger docs: http://localhost:8000/docs
- MinIO console: http://localhost:9001

## What's here

- `backend/` — FastAPI app (`/health` endpoint), SQLAlchemy set up for MySQL, a MinIO client
  ready to use. Runs with `--reload` in the container, and the source is bind-mounted, so
  code edits take effect immediately.
- `frontend/` — SvelteKit + Vite + Tailwind, single placeholder page. Runs `vite dev` in the
  container with the source bind-mounted, so it also hot-reloads.
- `docker-compose.yml` — brings up `mysql`, `minio`, `backend`, `frontend` together.

## Before deploying to production!!!!!

**This template is configured for local development only.** Both containers currently run
dev servers (`uvicorn --reload`, `vite dev`) with source directories bind-mounted for hot
reload — this is not how you want to run things in production. Before deploying:

- **Frontend:** switch from `vite dev` to a static production build. Run `npm run build`
  and serve the output (`frontend/build/`) from something like Nginx, or switch
  `svelte.config.js` to `@sveltejs/adapter-node` (already in `package.json`'s
  devDependencies) and run the built Node server instead of the Vite dev server.
- **Backend:** drop `--reload` from the `uvicorn` command, and run it behind a proper ASGI
  server setup (e.g. multiple `uvicorn` workers behind Nginx, or `gunicorn` with the
  uvicorn worker class) instead of the single dev process.
- **Both:** stop bind-mounting the source directories in `docker-compose.yml` — the built
  image should contain the code you're shipping, not rely on the host filesystem.
- Replace the default credentials in `.env` with real secrets, and don't commit `.env`.

## Ports

| Service  | Default port | Env var |
|----------|------|---------|
| Frontend | 3000 | `FRONTEND_PORT` |
| Backend  | 8000 | `BACKEND_PORT` |
| MySQL    | 3306 | `MYSQL_PORT` |
| MinIO API | 9000 | `MINIO_API_PORT` |
| MinIO console | 9001 | `MINIO_CONSOLE_PORT` |

`./start.sh` picks the next free port per service if the default is taken (e.g. 3000 ->
3001 -> 3002...) and prints the actual URLs after startup — check its output rather than
assuming the defaults above.
