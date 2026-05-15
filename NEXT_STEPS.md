# Tomorrow's launch — step by step

Everything is built. Five tasks remain to get the dashboard live + presented.

## 1. Preview locally (5 min)

```bash
cd "/Users/riddhi/Desktop/MMC/Media Partner 2026/mmc-sourcing-dashboard"
python3 -m http.server 8080
```

Open <http://localhost:8080> in a browser. Password: **`mmc2026`** (you can change this — edit `DASHBOARD_PASSWORD` near the top of the `<script>` block in `index.html`).

Click through all 5 tabs. If anything looks off, tell me before you push.

## 2. Push to GitHub (5 min)

In your terminal, from inside the dashboard folder:

```bash
cd "/Users/riddhi/Desktop/MMC/Media Partner 2026/mmc-sourcing-dashboard"
git init
git add .
git commit -m "Initial dashboard build · v1 snapshot"
```

Then create a new repo on GitHub called `mmc-sourcing-dashboard` (do NOT initialize it with a README — leave it empty). Then:

```bash
git remote add origin https://github.com/riddhichopra96/mmc-sourcing-dashboard.git
git branch -M main
git push -u origin main
```

## 3. Deploy to Vercel (5 min)

Go to <https://vercel.com/new> → import the `mmc-sourcing-dashboard` repo from GitHub.

Settings:
- **Framework Preset:** Other
- **Root Directory:** `./`
- **Build Command:** (leave blank)
- **Output Directory:** `./`

Click Deploy. You'll get a URL like `mmc-sourcing-dashboard.vercel.app` in ~30 seconds.

## 4. Verify the live URL (2 min)

Open the Vercel URL. Confirm:

- [ ] Password gate shows up
- [ ] Password `mmc2026` works
- [ ] All five tabs render with real data
- [ ] Tab switching is instant
- [ ] Directory search works
- [ ] On phone, layout adapts (single column)

If anything breaks live but worked locally — it's almost always a fetch path issue. Ping me with a screenshot.

## 5. (Optional) Custom domain or share

Default Vercel URL is fine for tomorrow. If you want a custom domain, settings → domains, add it, Vercel handles SSL.

To share with the team, just send the URL + password.

---

## What to say tomorrow if questions come up

**"How does it stay updated?"**

> Today it's a snapshot of our current pipeline state. This week we wire it to Google Sheets — once that's done, every edit to the live pipeline sheet flows to the dashboard automatically. No one needs to touch the dashboard to keep it current.

**"What can it do that other tools don't?"**

> Three things. One, it's the first MMC tool that reasons end-to-end — from sourcing through to deployment — in one view. Two, the agent's logic is transparent — every score has a traceable rubric, every recommendation is auditable. Three, it learns. Every pass-reason, every reply, every new LP that comes on board makes the next decision sharper.

**"Where did the data come from?"**

> Pipeline.xlsx (the broader outreach) and Pipeline Companies.xlsx (the deal-stage tracker) — both lifted directly. 196 companies sourced, 34 in detailed pipeline, 16 closed YTD, $33M deployed. Real numbers.

**"What's next?"**

> Three phases. Phase 1, snapshot — what you're seeing today. Phase 2 this week, live sync from Google Sheets so the dashboard updates itself. Phase 3 over the next month, full automation — the agent pushes its sourcing output directly to the sheet, the team edits stages as deals progress, the dashboard never gets touched. Closed loop.

---

## Files in this repo

```
mmc-sourcing-dashboard/
├── index.html              ← the dashboard (single file, all 5 tabs)
├── data/data.json          ← the data feed (will be regenerated weekly)
├── scripts/build_data.py   ← future refresh script (stub for now)
├── vercel.json             ← Vercel config
├── package.json            ← project metadata
├── .gitignore
├── README.md               ← repo readme
└── NEXT_STEPS.md           ← this file
```

The agent's own repo (sourcing logic, scoring, drafting) stays at `github.com/riddhichopra96/mmc-sourcing-agent`. They're two systems that connect via data — keep them separate.
