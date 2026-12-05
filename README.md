# ⚔️ Dialectica AI — The Autonomous AI Argument Arena & Rhetoric SaaS

[![Python 3.13](https://img.shields.io/badge/Python-3.13-blue.svg)](https://www.python.org/)
[![Django 5.1](https://img.shields.io/badge/Django-5.1-092E20.svg)](https://www.djangoproject.com/)
[![TailwindCSS](https://img.shields.io/badge/Tailwind-CSS-38B2AC.svg)](https://tailwindcss.com/)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)

**Dialectica AI** is a production-grade, full-stack AI SaaS application that brings ancient Socratic dialectics into the machine learning era. Users can spar against distinct philosophical AI personas across 4 collegiate debate rounds, detect logical fallacies in real time, and receive rigorous multidimensional adjudications from an AI Chief Justice.

---

## 🌟 Key Features

### 1. Dual Match Modes
- **Human vs AI Sparring:** Choose any topic, select your stance (PRO or CON), and duel an AI persona across 4 structured rounds:
  1. *Round 1: Opening Arguments*
  2. *Round 2: Rebuttal & Counter-Points*
  3. *Round 3: Cross-Examination*
  4. *Round 4: Closing Statements*
- **AI vs AI Arena:** Spectate two intellectual titans (e.g., Socrates vs Techno-Optimist Neo) clash autonomously round by round.

### 2. Autonomous AI Personas with Distinct Styles
- 🏛️ **Socrates of Athens:** Socratic method, first-principles questioning, and logic.
- 🚀 **Techno-Optimist Neo:** Data-driven innovation, empirical progress, and future trends.
- 🏮 **Diogenes the Cynic:** Direct, common-sense street realism that cuts through academic jargon.
- ⚖️ **Legal Titan Sarah:** Evidence-based analysis, burden of proof, and legal precedents.
- ♟️ **Machiavellian Strategist:** Realpolitik, incentive structures, and strategic pragmatism.
- 🌐 **Utilitarian Philosopher:** Consequentialism, practical harm reduction, and measurable outcomes.

### 3. Real-Time Fallacy Radar
Live scanning during every round to detect and highlight common informal and rhetorical fallacies:
- *Strawman Arguments*
- *False Dichotomies*
- *Slippery Slope Hypotheses*
- *Appeals to Emotion*
- *Ad Hominem Undercurrents*
- *Hasty Generalizations*

### 4. Impartial AI Judge & 5-Dimension Radar Chart
At the end of round 4, the judging panel scores both debaters on a 0–100 scale visualized via **Chart.js** across:
1. **Logic & Coherence**
2. **Persuasiveness & Flow**
3. **Fallacy Resistance**
4. **Rhetoric & Clarity**
5. **Rebuttal Accuracy**

### 5. 100% Free & Unlimited Access with Elo Ranking
- **All Personas Unlocked:** Spar freely with any Grandmaster or Challenger persona with zero paywalls.
- **Unlimited Debates:** No daily caps or credit limits.
- **Competitive Elo Rating System:** Win matches (+25), lose matches (-18), or draw (+3) to climb the community leaderboard.

---

## 🛠️ Tech Stack

- **Backend:** Django 5.1 (Python 3.13)
- **Database:** SQLite (dev) / PostgreSQL (production-ready)
- **Frontend:** Django Templates + Tailwind CSS (dark mode) + Alpine.js + Chart.js + Lucide Icons
- **AI Architecture:** Pluggable engine supporting Google Gemini 1.5 Flash (`GEMINI_API_KEY`) with an intelligent, context-aware local dialectic simulation fallback engine that runs immediately with zero external dependencies.

---

## 🚀 Quick Start Guide

### 1. Activate the Virtual Environment
```bash
# On Windows PowerShell:
.\venv\Scripts\Activate.ps1

# Or run directly using the venv python executable:
.\venv\Scripts\python.exe manage.py ...
```

### 2. Database Setup & Seeding
```bash
# Run migrations (already generated):
.\venv\Scripts\python.exe manage.py migrate

# Seed subscription plans, personas, and featured topics:
.\venv\Scripts\python.exe manage.py seed_data

# (Optional) Seed realistic showcase matches for the community arena:
.\venv\Scripts\python.exe manage.py seed_matches
```

### 3. Start the Server
```bash
.\venv\Scripts\python.exe manage.py runserver 127.0.0.1:8001
```
Visit **`http://127.0.0.1:8001/`** in your browser.

---

## 🔑 Admin Access Setup

- **Admin Console:** `http://127.0.0.1:8001/admin/`
- Create an admin account locally using Django's interactive prompt:
  ```bash
  .\venv\Scripts\python.exe manage.py createsuperuser
  ```
- Or, for automated seeding, set `DJANGO_SUPERUSER_USERNAME` and `DJANGO_SUPERUSER_PASSWORD` in your `.env` file before running `seed_data`.

---

## 🧪 Running Automated Tests

```bash
.\venv\Scripts\python.exe manage.py test debates
```
All tests verify speech generation, live fallacy detection, adjudication calculations, and HTTP status codes.
