StockPulse – AI-Powered Stock Market Dashboard

StockPulse is a full-stack stock market dashboard designed to help users monitor stock prices, manage investment portfolios, track watchlists, configure price alerts, and analyze financial news sentiment using Machine Learning.

The project combines **React, Python, FastAPI, PostgreSQL, and Machine Learning** to build an interactive financial analytics platform.

## Project Overview

StockPulse aims to provide a centralized platform for stock market monitoring and portfolio management.

### Key Features

- **Interactive Stock Dashboard:** Visualize stock market information through an interactive dashboard.
- **Candlestick Charts:** Explore historical stock price movements using interactive charts.
- **Watchlist Management:** Track selected stocks and monitor their price changes.
- **Portfolio Management:** Store stock holdings, purchase prices, and portfolio information.
- **Price Alerts:** Configure custom price thresholds for selected stocks.
- **AI-Based Sentiment Analysis:** Classify financial news headlines as Bullish or Bearish using Natural Language Processing and Machine Learning.
- **Market Data Integration:** Retrieve stock market data through the Finnhub API.

*Note: Features are being implemented incrementally. Some dashboard components currently use demonstration data and are not yet connected to the backend.*

## Technology Stack

| Component | Technology |
|---|---|
| Frontend | React.js, JavaScript, CSS |
| Build Tool | Vite |
| Charts | TradingView Lightweight Charts |
| Backend | Python, FastAPI |
| Database | PostgreSQL |
| ORM | SQLAlchemy |
| Database Driver | Psycopg |
| Market Data API | Finnhub |
| Machine Learning | Scikit-learn |
| NLP | TF-IDF, Logistic Regression |
| Data Processing | Pandas, NumPy |
| Model Persistence | Joblib |
| Version Control | Git, GitHub |

## System Architecture

```text
                 USER
                   |
                   v
          REACT FRONTEND
                   |
             REST API Calls
                   |
                   v
            FASTAPI BACKEND
                   |
          +--------+--------+
          |                 |
          v                 v
    PostgreSQL         MARKET DATA
     DATABASE           FINNHUB API
          |                 |
          +--------+--------+
                   |
                   v
           DATA PROCESSING
                   |
                   v
           ML SENTIMENT MODEL
                   |
                   v
          DASHBOARD RESPONSE
```

## Project Structure

```text
StockPulse/
│
├── backend/
│   ├── main.py
│   ├── config.py
│   ├── database.py
│   │
│   ├── models/
│   ├── routes/
│   │   ├── stocks.py
│   │   ├── watchlist.py
│   │   ├── portfolio.py
│   │   ├── alerts.py
│   │   └── sentiment.py
│   │
│   ├── services/
│   │   ├── market_data.py
│   │   └── alert_service.py
│   │
│   └── ml/
│       ├── train_model.py
│       └── predict.py
│
├── frontend/
│   ├── src/
│   ├── public/
│   ├── package.json
│   └── vite.config.js
│
├── dataset/
├── notebooks/
├── tests/
│
├── .env
├── .gitignore
├── requirements.txt
└── README.md
```

## Installation and Setup

### 1. Clone the Repository

```bash
git clone https://github.com/Chini1234/StockPulse-AI.git
cd StockPulse-AI
```

### 2. Set Up the Python Environment

```bash
conda create -n stockpulse python=3.11 -y
conda activate stockpulse
```

### 3. Install Backend Dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure Environment Variables

Create a `.env` file in the project root:

```env
FINNHUB_API_KEY=your_finnhub_api_key
DATABASE_URL=postgresql+psycopg://stockpulse_user:your_password@localhost:5432/stockpulse
ENVIRONMENT=development
```

Replace the placeholders with your own credentials.

Never commit `.env` or expose API keys and database passwords.

### 5. Set Up PostgreSQL

Install and start PostgreSQL, then create the project database and user.

```sql
CREATE USER stockpulse_user WITH PASSWORD 'your_password';

CREATE DATABASE stockpulse OWNER stockpulse_user;
```

Ensure the `DATABASE_URL` in `.env` matches your PostgreSQL credentials.

### 6. Start the Backend

```bash
uvicorn backend.main:app --reload
```

Backend API documentation (once the FastAPI application is configured):

http://127.0.0.1:8000/docs

### 7. Start the Frontend

Open another terminal:

```bash
conda activate stockpulse
cd frontend
npm install
npm run dev
```

Open the local URL displayed by Vite in your browser.

http://localhost:5174/**
