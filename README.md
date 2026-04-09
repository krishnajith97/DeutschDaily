# DeutschDaily 🇩🇪

A German vocabulary learning app with a React PWA frontend and a Telegram bot that delivers a new word every day — categorized by real-life contexts like office, home, social, and automotive/AI.

---

## Features

- 📚 Daily German word delivered via Telegram bot
- 🗂️ Words categorized by context: Office, Home, Social, Automotive/AI
- 💡 Each word includes: translation, example sentence, grammar info
- 📱 React PWA — installable on Android/iOS from the browser
- 🔔 Scheduled daily delivery via bot

---

## Screenshots

| Home | Category Filter | Mobile |
|---|---|---|
| ![Home](docs/screenshots/home.png) | ![Category](docs/screenshots/category.png) | ![Mobile](docs/screenshots/mobile.png) |

---

## Project Structure

```
DeutschDaily/
├── frontend/         # React PWA
│   ├── public/
│   └── src/
│       ├── components/
│       ├── App.jsx
│       └── index.js
├── bot/              # Telegram bot (Python)
│   ├── bot.py
│   └── scheduler.py
├── backend/          # Word data & API
│   ├── words.json
│   └── api.py
├── .env.example
├── requirements.txt
└── README.md
```

---

## Tech Stack

| Layer | Technology |
|---|---|
| Frontend | React, Tailwind CSS, Vite (PWA) |
| Bot | Python, python-telegram-bot |
| Backend | FastAPI |
| Deployment | GitHub Pages (frontend), Railway / Render (bot + API) |

---

## Getting Started

### 1. Clone the repo

```bash
git clone https://github.com/krishnajith97/DeutschDaily.git
cd DeutschDaily
```

### 2. Set up environment variables

```bash
cp .env.example .env
# Fill in your TELEGRAM_BOT_TOKEN and CHAT_ID
```

### 3. Install Python dependencies

```bash
pip install -r requirements.txt
```

### 4. Run the bot

```bash
python bot/bot.py
```

### 5. Run the frontend

```bash
cd frontend
npm install
npm run dev
```

---

## Bot Commands

| Command | Description |
|---|---|
| `/start` | Subscribe to daily words |
| `/word` | Get today's word immediately |
| `/category office` | Get a word from the office category |
| `/category social` | Get a word from the social category |
| `/stop` | Unsubscribe |

---

## Word Categories

- **Office** — Meetings, emails, workplace vocabulary
- **Home** — Daily household German
- **Social** — Greetings, small talk, going out
- **Automotive / AI** — Technical vocabulary for engineering contexts

---

## Deployment

### Frontend → GitHub Pages

```bash
cd frontend
npm run build
# Push /dist to gh-pages branch
```

### Bot + API → Railway / Render

Set environment variables on your hosting platform and deploy from the `/bot` and `/backend` directories.

---

## License

MIT
