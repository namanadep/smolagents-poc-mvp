// Smolagents Web App MVP Engine
document.addEventListener('DOMContentLoaded', () => {
    initNavigation();
    initCharts();
});

let currentQueryType = 'portfolio';

function initNavigation() {
    const navBtns = document.querySelectorAll('.nav-btn');
    const tabPanes = document.querySelectorAll('.tab-pane');

    navBtns.forEach(btn => {
        btn.addEventListener('click', () => {
            const targetTab = btn.getAttribute('data-tab');

            navBtns.forEach(b => b.classList.remove('active'));
            tabPanes.forEach(p => p.classList.remove('active'));

            btn.classList.add('active');
            document.getElementById(`tab-${targetTab}`).classList.add('active');
        });
    });
}

const PRESETS = {
    portfolio: {
        query: "I hold 15 shares of NVDA, 10 shares of AAPL, and 5 shares of MSFT. Calculate my portfolio value and find the top contributor.",
        code: `
# Smolagents CodeAgent Step 1 Execution Code:
shares = {'NVDA': 15, 'AAPL': 10, 'MSFT': 5}
portfolio_total = calculate_portfolio_value(shares)

prices = {t: fetch_stock_price(t) * c for t, c in shares.items()}
top_stock = max(prices, key=prices.get)

final_answer(f"Total Portfolio Value: \${portfolio_total:,.2f}. Highest contributor is {top_stock} (\${prices[top_stock]:,.2f}).")
        `,
        result: "Total Portfolio Value: $6,562.50. Highest contributor is MSFT ($2,244.50)."
    },
    growth: {
        query: "Calculate the revenue growth rate from $1,500,000 to $2,450,000.",
        code: `
# Smolagents CodeAgent Step 1 Execution Code:
growth = calculate_growth_rate(initial_value=1500000, final_value=2450000)
final_answer(f"Revenue Growth Rate: {growth:.2f}%")
        `,
        result: "Revenue Growth Rate: 63.33%"
    },
    loop: {
        query: "Iterate through NVDA, AAPL, and TSLA, get prices, and filter stocks above $200.",
        code: `
# Smolagents CodeAgent Single-Step Loop Execution Code:
tickers = ['NVDA', 'AAPL', 'TSLA']
high_value_stocks = {}

for ticker in tickers:
    price = fetch_stock_price(ticker)
    if price > 200:
        high_value_stocks[ticker] = price

final_answer(f"Stocks above $200: {high_value_stocks}")
        `,
        result: "Stocks above $200: {'AAPL': 224.5, 'TSLA': 210.8}"
    }
};

function runPreset(type) {
    currentQueryType = type;
    executeCurrentSim();
}

function executeCurrentSim() {
    const data = PRESETS[currentQueryType];
    const trace = document.getElementById('trace-output');

    trace.innerHTML = `
        <div class="trace-step">
            <div class="step-title">📥 User Task Request</div>
            <div>"${data.query}"</div>
        </div>

        <div class="trace-step">
            <div class="step-title">🧠 Step 1: Smolagents Code Generation & AST Security Check</div>
            <pre class="step-code"><code>${data.code.trim()}</code></pre>
            <div style="font-size:0.8rem; color:#94a3b8;">✔ Passed AST Interpreter Checks (Whitelisted Math, Loops, Tool Calls)</div>
        </div>

        <div class="trace-step">
            <div class="step-title">🎯 Final Answer (Extracted via final_answer())</div>
            <div class="step-result">${data.result}</div>
        </div>
    `;
}

function initCharts() {
    const tokenCtx = document.getElementById('tokenChart');
    if (tokenCtx) {
        new Chart(tokenCtx, {
            type: 'bar',
            data: {
                labels: ['Traditional JSON Tools', 'Smolagents Code Actions'],
                datasets: [{
                    label: 'Prompt Token Overhead per Task',
                    data: [2850, 1620],
                    backgroundColor: ['#ef4444', '#8b5cf6'],
                    borderRadius: 8
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: { legend: { display: false } },
                scales: {
                    y: { ticks: { color: '#94a3b8' }, grid: { color: 'rgba(255,255,255,0.05)' } },
                    x: { ticks: { color: '#f8fafc' }, grid: { display: false } }
                }
            }
        });
    }

    const stepCtx = document.getElementById('stepChart');
    if (stepCtx) {
        new Chart(stepCtx, {
            type: 'bar',
            data: {
                labels: ['Traditional JSON Tools', 'Smolagents Code Actions'],
                datasets: [{
                    label: 'LLM Round-Trip Steps',
                    data: [4, 1],
                    backgroundColor: ['#f59e0b', '#10b981'],
                    borderRadius: 8
                }]
            },
            options: {
                responsive: true,
                maintainAspectRatio: false,
                plugins: { legend: { display: false } },
                scales: {
                    y: { ticks: { color: '#94a3b8', stepSize: 1 }, grid: { color: 'rgba(255,255,255,0.05)' } },
                    x: { ticks: { color: '#f8fafc' }, grid: { display: false } }
                }
            }
        });
    }
}
