
import { useEffect, useRef, useState } from "react";
import {
  Activity, Bell, BriefcaseBusiness, ChartCandlestick,
  ChevronDown, LayoutDashboard, Plus, Search, Settings,
  TrendingDown, TrendingUp, Wallet, X
} from "lucide-react";
import { createChart, CandlestickSeries } from "lightweight-charts";
import "./App.css";

// Temporary sample data. We will replace this with FastAPI data.
const initialStocks = [
  { symbol: "AAPL", name: "Apple Inc.", price: 273.45, change: 1.82 },
  { symbol: "MSFT", name: "Microsoft", price: 521.30, change: 0.94 },
  { symbol: "NVDA", name: "NVIDIA", price: 182.67, change: 3.21 },
  { symbol: "GOOGL", name: "Alphabet", price: 192.50, change: -0.65 },
  { symbol: "AMZN", name: "Amazon", price: 224.18, change: -1.12 },
];

const sampleCandles = [
  { time: "2026-11-30", open: 258, high: 263, low: 256, close: 261 },
  { time: "2026-12-01", open: 261, high: 265, low: 259, close: 263 },
  { time: "2026-12-02", open: 263, high: 267, low: 260, close: 261 },
  { time: "2026-12-03", open: 261, high: 264, low: 257, close: 259 },
  { time: "2026-12-04", open: 259, high: 268, low: 258, close: 266 },
  { time: "2026-12-07", open: 266, high: 270, low: 263, close: 268 },
  { time: "2026-12-08", open: 268, high: 272, low: 265, close: 270 },
  { time: "2026-12-09", open: 270, high: 274, low: 267, close: 271 },
  { time: "2026-12-10", open: 271, high: 276, low: 269, close: 274 },
  { time: "2026-12-11", open: 274, high: 278, low: 270, close: 272 },
  { time: "2026-12-14", open: 272, high: 276, low: 270, close: 275 },
  { time: "2026-12-15", open: 275, high: 279, low: 271, close: 273 },
];

function CandlestickChart({ symbol }) {
  const chartContainer = useRef(null);

  useEffect(() => {
    if (!chartContainer.current) return;

    const chart = createChart(chartContainer.current, {
      width: chartContainer.current.clientWidth,
      height: 340,
      layout: {
        background: { color: "#111827" },
        textColor: "#94a3b8",
      },
      grid: {
        vertLines: { color: "#1e293b" },
        horzLines: { color: "#1e293b" },
      },
      rightPriceScale: { borderColor: "#334155" },
      timeScale: { borderColor: "#334155" },
      crosshair: { mode: 1 },
    });

    const candleSeries = chart.addSeries(CandlestickSeries, {
      upColor: "#22c55e",
      downColor: "#ef4444",
      borderUpColor: "#22c55e",
      borderDownColor: "#ef4444",
      wickUpColor: "#22c55e",
      wickDownColor: "#ef4444",
    });

    // Slightly adjust sample prices for different selected stocks.
    const stockOffset = {
      AAPL: 0,
      MSFT: 240,
      NVDA: -90,
      GOOGL: -70,
      AMZN: -40,
    }[symbol] ?? 0;

    const chartData = sampleCandles.map((candle) => ({
      ...candle,
      open: candle.open + stockOffset,
      high: candle.high + stockOffset,
      low: candle.low + stockOffset,
      close: candle.close + stockOffset,
    }));

    candleSeries.setData(chartData);
    chart.timeScale().fitContent();

    const resizeObserver = new ResizeObserver((entries) => {
      if (entries.length > 0) {
        chart.applyOptions({
          width: entries[0].contentRect.width,
        });
      }
    });

    resizeObserver.observe(chartContainer.current);

    return () => {
      resizeObserver.disconnect();
      chart.remove();
    };
  }, [symbol]);

  return <div ref={chartContainer} className="chart-container" />;
}

function App() {
  const [stocks] = useState(initialStocks);
  const [selectedStock, setSelectedStock] = useState(initialStocks[0]);
  const [sentimentEnabled, setSentimentEnabled] = useState(false);
  const [activePage, setActivePage] = useState("Dashboard");
  const [alertSymbol, setAlertSymbol] = useState("AAPL");
  const [alertPrice, setAlertPrice] = useState("");
  const [alerts, setAlerts] = useState([]);
  const [searchTerm, setSearchTerm] = useState("");

  const filteredStocks = stocks.filter((stock) =>
    stock.symbol.toLowerCase().includes(searchTerm.toLowerCase()) ||
    stock.name.toLowerCase().includes(searchTerm.toLowerCase())
  );

  function addAlert(event) {
    event.preventDefault();

    const price = Number(alertPrice);
    if (!Number.isFinite(price) || price <= 0) {
      window.alert("Please enter a valid target price.");
      return;
    }

    setAlerts((current) => [
      ...current,
      { id: Date.now(), symbol: alertSymbol, price },
    ]);

    setAlertPrice("");
  }

  function removeAlert(id) {
    setAlerts((current) => current.filter((alert) => alert.id !== id));
  }

  return (
    <div className="app-shell">
      <aside className="sidebar">
        <div className="brand">
          <div className="brand-icon"><Activity size={23} /></div>
          <span>Stock<span className="brand-accent">Pulse</span></span>
        </div>

        <div className="sidebar-label">WORKSPACE</div>

        {[
          { name: "Dashboard", icon: LayoutDashboard },
          { name: "Portfolio", icon: BriefcaseBusiness },
          { name: "Watchlist", icon: ChartCandlestick },
          { name: "Alerts", icon: Bell },
        ].map(({ name, icon: Icon }) => (
          <button
            key={name}
            className={`nav-item ${activePage === name ? "active" : ""}`}
            onClick={() => setActivePage(name)}
          >
            <Icon size={18} />
            <span>{name}</span>
            {name === "Alerts" && alerts.length > 0 && (
              <span className="nav-count">{alerts.length}</span>
            )}
          </button>
        ))}

        <div className="sidebar-bottom">
          <button className="nav-item" onClick={() => setActivePage("Settings")}>
            <Settings size={18} />
            <span>Settings</span>
          </button>
          <div className="profile">
            <div className="avatar">SP</div>
            <div>
              <strong>StockPulse User</strong>
              <small>Personal account</small>
            </div>
          </div>
        </div>
      </aside>

      <main className="main-content">
        <header className="topbar">
          <div>
            <div className="breadcrumb">Workspace / {activePage}</div>
            <h1>{activePage}</h1>
          </div>
          <div className="topbar-right">
            <span className="market-status">
              <span className="status-dot" /> Demo market data
            </span>
            <button className="icon-button" aria-label="Notifications">
              <Bell size={19} />
            </button>
            <div className="top-avatar">SP</div>
          </div>
        </header>

        {activePage === "Dashboard" && (
          <>
            <section className="welcome-row">
              <div>
                <h2>Market overview</h2>
                <p>Track your stocks, monitor performance and explore market trends.</p>
              </div>
              <div className="date-chip">15 December 2026 <ChevronDown size={15} /></div>
            </section>

            <section className="metrics-grid">
              <div className="metric-card">
                <div className="metric-top">
                  <span>Portfolio value</span><Wallet size={18} />
                </div>
                <h2>$24,680.50</h2>
                <p className="positive"><TrendingUp size={15} /> +2.45% <span>today</span></p>
              </div>
              <div className="metric-card">
                <div className="metric-top">
                  <span>Today's gain</span><Activity size={18} />
                </div>
                <h2 className="positive-text">+$586.20</h2>
                <p className="positive"><TrendingUp size={15} /> +1.82% <span>today</span></p>
              </div>
              <div className="metric-card">
                <div className="metric-top">
                  <span>Watchlist stocks</span><ChartCandlestick size={18} />
                </div>
                <h2>{stocks.length}</h2>
                <p className="muted">Stocks you're tracking</p>
              </div>
              <div className="metric-card">
                <div className="metric-top">
                  <span>Active alerts</span><Bell size={18} />
                </div>
                <h2>{alerts.length}</h2>
                <p className="muted">Your price notifications</p>
              </div>
            </section>

            <section className="content-grid">
              <div className="panel chart-panel">
                <div className="panel-heading">
                  <div>
                    <h3>Stock performance</h3>
                    <p>Interactive candlestick chart</p>
                  </div>
                  <div className="chart-symbol">
                    <strong>{selectedStock.symbol}</strong>
                    <span>{selectedStock.name}</span>
                  </div>
                </div>

                <div className="selected-price">
                  <strong>${selectedStock.price.toFixed(2)}</strong>
                  <span className={selectedStock.change >= 0 ? "positive" : "negative"}>
                    {selectedStock.change >= 0 ? "+" : ""}
                    {selectedStock.change.toFixed(2)}%
                  </span>
                </div>

                <div className="chart-periods">
                  {["1D", "1W", "1M", "3M", "1Y", "ALL"].map((period) => (
                    <button key={period} className={period === "1M" ? "period-active" : ""}>
                      {period}
                    </button>
                  ))}
                </div>

                <CandlestickChart symbol={selectedStock.symbol} />
                <div className="chart-footnote">
                  <span> <span className="legend-green" /> Bullish candle</span>
                  <span> <span className="legend-red" /> Bearish candle</span>
                  <span>Drag to pan · Scroll to zoom</span>
                </div>
              </div>

              <div className="panel watchlist-panel">
                <div className="panel-heading">
                  <div>
                    <h3>My watchlist</h3>
                    <p>Track your favourite stocks</p>
                  </div>
                  <button className="icon-button"><Plus size={18} /></button>
                </div>

                <div className="search-box">
                  <Search size={16} />
                  <input
                    value={searchTerm}
                    onChange={(event) => setSearchTerm(event.target.value)}
                    placeholder="Search stocks..."
                  />
                </div>

                <div className="stock-list">
                  {filteredStocks.map((stock) => (
                    <button
                      key={stock.symbol}
                      className={`stock-row ${selectedStock.symbol === stock.symbol ? "stock-selected" : ""} ${
                        sentimentEnabled
                          ? stock.change >= 0 ? "bullish-border" : "bearish-border"
                          : ""
                      }`}
                      onClick={() => setSelectedStock(stock)}
                    >
                      <div className="stock-logo">{stock.symbol.slice(0, 1)}</div>
                      <div className="stock-name">
                        <strong>{stock.symbol}</strong>
                        <small>{stock.name}</small>
                      </div>
                      <div className="stock-quote">
                        <strong>${stock.price.toFixed(2)}</strong>
                        <small className={stock.change >= 0 ? "positive" : "negative"}>
                          {stock.change >= 0 ? "+" : ""}{stock.change.toFixed(2)}%
                        </small>
                      </div>
                    </button>
                  ))}
                  {filteredStocks.length === 0 && (
                    <p className="empty-state">No matching stocks found.</p>
                  )}
                </div>

                <div className="sentiment-control">
                  <div>
                    <strong>AI sentiment analysis</strong>
                    <small>Color stock cards by demo sentiment</small>
                  </div>
                  <button
                    className={`toggle ${sentimentEnabled ? "toggle-on" : ""}`}
                    onClick={() => setSentimentEnabled((value) => !value)}
                    aria-label="Toggle sentiment analysis"
                    aria-pressed={sentimentEnabled}
                  >
                    <span />
                  </button>
                </div>
                {sentimentEnabled && (
                  <div className="sentiment-legend">
                    <span className="bullish-label">● Bullish</span>
                    <span className="bearish-label">● Bearish</span>
                    <small>Demo classification based on sample price movement, not news.</small>
                  </div>
                )}
              </div>
            </section>

            <section className="bottom-grid">
              <div className="panel alert-panel">
                <div className="panel-heading">
                  <div>
                    <h3><Bell size={17} /> Create price alert</h3>
                    <p>Set a target price to monitor</p>
                  </div>
                </div>

                <form onSubmit={addAlert} className="alert-form">
                  <label>
                    Stock symbol
                    <select value={alertSymbol} onChange={(event) => setAlertSymbol(event.target.value)}>
                      {stocks.map((stock) => (
                        <option key={stock.symbol} value={stock.symbol}>{stock.symbol}</option>
                      ))}
                    </select>
                  </label>
                  <label>
                    Target price ($)
                    <input
                      type="number"
                      min="0.01"
                      step="0.01"
                      value={alertPrice}
                      onChange={(event) => setAlertPrice(event.target.value)}
                      placeholder="e.g. 250.00"
                      required
                    />
                  </label>
                  <button type="submit" className="primary-button">
                    <Plus size={16} /> Add alert
                  </button>
                </form>

                <div className="alert-list">
                  {alerts.length === 0 ? (
                    <p className="empty-state">No alerts created yet.</p>
                  ) : alerts.map((alert) => (
                    <div className="alert-row" key={alert.id}>
                      <span><strong>{alert.symbol}</strong> below ${alert.price.toFixed(2)}</span>
                      <button onClick={() => removeAlert(alert.id)} aria-label="Remove alert">
                        <X size={16} />
                      </button>
                    </div>
                  ))}
                </div>
              </div>

              <div className="panel portfolio-panel">
                <div className="panel-heading">
                  <div>
                    <h3><BriefcaseBusiness size={17} /> Portfolio snapshot</h3>
                    <p>Your investment overview</p>
                  </div>
                  <button className="text-button" onClick={() => setActivePage("Portfolio")}>
                    View portfolio
                  </button>
                </div>
                <div className="portfolio-total">
                  <span>Total investment value</span>
                  <strong>$24,680.50</strong>
                </div>
                <div className="portfolio-bar">
                  <span /><span /><span /><span />
                </div>
                <div className="portfolio-legend">
                  <span>● Technology</span>
                  <span>● Healthcare</span>
                  <span>● Finance</span>
                  <span>● Other</span>
                </div>
                <p className="muted portfolio-note">
                  Sample portfolio figures for interface demonstration.
                </p>
              </div>
            </section>
          </>
        )}

        {activePage !== "Dashboard" && (
          <section className="panel placeholder-panel">
            <h2>{activePage}</h2>
            <p>This section will be connected to the backend in the next development steps.</p>
            <button className="primary-button" onClick={() => setActivePage("Dashboard")}>
              Return to dashboard
            </button>
          </section>
        )}

        <footer className="footer">
          StockPulse · Educational stock-market dashboard · Sample data, not investment advice
        </footer>
      </main>
    </div>
  );
}

export default App;