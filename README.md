# 📊 Stock Intelligence Dashboard

[![Deployed on Render](https://img.shields.io/badge/Deployed%20on-Render-blue?style=for-the-badge&logo=render)](https://stock-intelligence-dashboard-lnfh.onrender.com)
[![FastAPI](https://img.shields.io/badge/FastAPI-0.104.1-009688?style=for-the-badge&logo=fastapi)](https://fastapi.tiangolo.com/)
[![Python](https://img.shields.io/badge/Python-3.11-3776AB?style=for-the-badge&logo=python)](https://www.python.org/)
[![SQLite](https://img.shields.io/badge/SQLite-003B57?style=for-the-badge&logo=sqlite)](https://www.sqlite.org/)

> A comprehensive real-time stock market intelligence platform with interactive visualizations, advanced analytics, and intelligent insights for Indian stock markets (NSE).

## 🌟 Live Demo

**🚀 Check out the live application:** [https://stock-intelligence-dashboard-lnfh.onrender.com](https://stock-intelligence-dashboard-lnfh.onrender.com)

**📚 API Documentation:** [https://stock-intelligence-dashboard-lnfh.onrender.com/docs](https://stock-intelligence-dashboard-lnfh.onrender.com/docs)

## ✨ Features

### 📈 Data Analytics
- **Real-time Stock Data** - Live data from Yahoo Finance API
- **52-Week High/Low** - Automatic detection of yearly highs and lows
- **Moving Averages** - 7-day and 30-day technical indicators
- **Volatility Score** - Risk assessment for each stock
- **Daily Returns** - Percentage change calculation

### 🎨 Modern UI/UX
- **Glass-morphism Design** - Modern frosted glass aesthetic
- **Animated Background** - Dynamic gradient spheres
- **Responsive Layout** - Works on desktop, tablet, and mobile
- **Interactive Charts** - Beautiful visualizations with Chart.js
- **Real-time Clock** - Live timestamp display

### 🔧 Features
- **Stock Comparison** - Compare performance of two stocks
- **Market Mood Index** - Proprietary sentiment indicator
- **Top Gainers** - Weekly best performing stocks
- **Export to CSV** - Download historical data
- **Date Range Filters** - 7D, 30D, 90D, 180D views
- **Fullscreen Mode** - Enhanced viewing experience

### 🚀 API Endpoints
| Endpoint | Method | Description |
|----------|--------|-------------|
| `/companies` | GET | List all available stocks |
| `/data/{symbol}` | GET | Get historical stock data |
| `/summary/{symbol}` | GET | Get 52-week high/low and averages |
| `/compare` | GET | Compare two stocks performance |
| `/top-gainers` | GET | Get top performing stocks |
| `/market-mood` | GET | Market sentiment index |
| `/52-week-highs` | GET | Stocks at yearly highs |
| `/health` | GET | Health check endpoint |

## 🛠️ Tech Stack

### Backend
| Technology | Version | Purpose |
|------------|---------|---------|
| FastAPI | 0.104.1 | REST API framework |
| SQLAlchemy | 2.0.23 | ORM for database |
| SQLite | - | Database |
| yfinance | 0.2.33 | Stock data fetching |
| Pandas | 2.1.3 | Data manipulation |
| NumPy | 1.24.3 | Numerical computations |

### Frontend
| Technology | Purpose |
|------------|---------|
| HTML5 | Structure |
| CSS3 | Styling & Animations |
| JavaScript | Interactivity |
| Chart.js | Charts & Graphs |
| Font Awesome | Icons |
| Google Fonts | Typography |

## 📦 Installation

### Prerequisites
- Python 3.11 or higher
- pip package manager
- Git (optional)

### Step-by-Step Setup

1. **Clone the repository**
```bash
git clone https://github.com/YOUR_USERNAME/stock-intelligence-dashboard.git
cd stock-intelligence-dashboard
