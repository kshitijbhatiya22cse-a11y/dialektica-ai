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
  1. *Round 1: Opening Salvo*
  2. *Round 2: Rebuttal & Critique*
  3. *Round 3: Cross-Examination & Edge Cases*
  4. *Round 4: Closing Synthesis*
- **AI vs AI Colosseum:** Spectate two intellectual titans (e.g., Socrates vs Techno-Optimist Neo) clash autonomously step-by-step.

### 2. Autonomous AI Personas with Distinct Epistemologies
- 🏛️ **Socrates of Athens:** Elenchus, inquisitive first-principles questioning.
- 🚀 **Techno-Optimist Neo:** Exponential scaling curves, game theory, and empirical progress.
- 🏮 **Diogenes the Cynic:** Acerbic, anti-dogmatic street realism that cuts through academic puffery.
- ⚖️ **Legal Titan Sarah (Pro):** Constitutional law, statutory precedents, and strict burden of proof.
- ♟️ **Machiavellian Strategist (Pro):** Realpolitik, leverage mechanics, and human nature as it is.
- 🌐 **Utilitarian Philosopher:** Quantitative consequentialism and aggregate welfare optimization.

### 3. Real-Time Fallacy Radar
Live scanning during every round to detect and highlight common informal and rhetorical fallacies:
- *Strawman Arguments*
- *False Dichotomies*
- *Slippery Slope Hypotheses*
- *Appeals to Emotion*
- *Ad Hominem Undercurrents*
- *Hasty Generalizations*

### 4. Chief Justice Adjudication & 5-Dimension Radar Chart
At the end of round 4, the tribunal scores both combatants on a 0–100 scale visualized via **Chart.js** across:
1. **Logic & Coherence**
2. **Persuasiveness & Flow**
3. **Fallacy Resistance**
4. **Rhetoric & Eloquence**
5. **Rebuttal Precision**

### 5. SaaS Monetization & Elo Ranking
- **Free Sparrer ($0/mo):** 5 debates/day, Apprentice/Challenger personas, standard scoring.
- **Pro Master ($19/mo):** Unlimited debates, Grandmasters unlocked, custom topic creation, deep fallacy audits, AI vs AI Colosseum.
- **Socrates Elite ($49/mo):** Custom persona creation, team leaderboards, dedicated inference priority.
- **Competitive Elo Rating System:** Win matches (+25), lose matches (-18), or draw (+3) to climb from *Apprentice* to *Socrates Sovereign*.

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
.\venv\Scripts\python.exe manage.py runserver
```
Visit **`http://127.0.0.1:8000/`** in your browser.

---

## 🔑 Pre-Seeded Credentials

- **Admin Console:** `http://127.0.0.1:8000/admin/`
- **Username:** `admin`
- **Password:** `admin123`
- *(Admin profile is already upgraded to Pro Master with an active Elo rating of 1650)*

---

## 🧪 Running Automated Tests

```bash
.\venv\Scripts\python.exe manage.py test debates
```
All tests verify speech generation, live fallacy detection, adjudication calculations, and HTTP status codes.
