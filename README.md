# MMC Sourcing Intelligence Dashboard

Decision-grade view over MMC's sourcing agent and active pipeline. Five tabs: Brief, Active Pipeline, Universal Pipeline, The Agent, Directory.

## Quick start (local preview)

```bash
cd mmc-sourcing-dashboard
python3 -m http.server 8080
# open http://localhost:8080
```

The password gate runs client-side. Default password is `mmc2026`.

## Deploy to Vercel

1. Push this folder to a new GitHub repo:
   ```bash
   git init
   git add .
   git commit -m "Initial dashboard"
   git remote add origin https://github.com/riddhichopra96/mmc-sourcing-dashboard.git
   git push -u origin main
   ```

2. In Vercel:
   - Import the repo from GitHub
   - Framework preset: **Other** (static site)
   - Root directory: `./`
   - Build command: leave blank
   - Output directory: `./`
   - Deploy

3. Once deployed, you'll get a URL like `mmc-sourcing-dashboard.vercel.app`. The dashboard has a built-in client-side password gate — change the password by editing `DASHBOARD_PASSWORD` in `index.html`.

## Updating data

Today: `data/data.json` is a snapshot.

This week: A refresh script (`scripts/build_data.py`) will read your Pipeline.xlsx + Pipeline Companies.xlsx and regenerate data.json. Push to GitHub, Vercel auto-deploys.

Long-term: Google Sheets sync via Vercel cron (no terminal needed).

## Architecture

- `index.html` — the dashboard, all 5 tabs, real tab switching
- `data/data.json` — the data feed
- `scripts/build_data.py` — refresh script (regenerates data.json from Excel)
- `vercel.json` — deploy config

Calibrated on the MMC sourcing agent at github.com/riddhichopra96/mmc-sourcing-agent.
