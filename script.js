// Smooth scrolling for navigation
document.querySelectorAll('a[href^="#"]').forEach(anchor => {
    anchor.addEventListener('click', function (e) {
        e.preventDefault();
        const target = document.querySelector(this.getAttribute('href'));
        if (target) {
            target.scrollIntoView({ behavior: 'smooth', block: 'start' });
        }
    });
});

// Active navigation highlighting
window.addEventListener('scroll', () => {
    const sections = document.querySelectorAll('.section, .hero');
    const navLinks = document.querySelectorAll('.nav-links a');
    
    let current = '';
    sections.forEach(section => {
        const sectionTop = section.offsetTop;
        const sectionHeight = section.clientHeight;
        if (pageYOffset >= sectionTop - 200) {
            current = section.getAttribute('id');
        }
    });
    
    navLinks.forEach(link => {
        link.classList.remove('active');
        if (link.getAttribute('href') === `#${current}`) {
            link.classList.add('active');
        }
    });
});

// API Functions

// Fetch Cryptocurrency Price
async function fetchCryptoPrice() {
    const crypto = document.getElementById('crypto-select').value;
    const resultDiv = document.getElementById('crypto-result');
    resultDiv.innerHTML = '<div class="loading"></div> Fetching data...';
    
    try {
        const response = await fetch(`https://api.coingecko.com/api/v3/simple/price?ids=${crypto}&vs_currencies=usd,inr&include_24hr_change=true&include_market_cap=true`);
        const data = await response.json();
        
        const cryptoData = data[crypto];
        const change = cryptoData.usd_24h_change.toFixed(2);
        const changeClass = change >= 0 ? 'success' : 'error';
        
        resultDiv.className = `result-box ${changeClass}`;
        resultDiv.innerHTML = `
            <strong>${crypto.toUpperCase()}</strong><br>
            💵 USD: $${cryptoData.usd.toLocaleString()}<br>
            ₹ INR: ₹${cryptoData.inr.toLocaleString()}<br>
            📊 24h Change: ${change}%<br>
            📈 Market Cap: $${(cryptoData.usd * 1000000).toLocaleString()}
        `;
    } catch (error) {
        resultDiv.className = 'result-box error';
        resultDiv.innerHTML = `❌ Error: ${error.message}`;
    }
}

// Fetch Stock Price (Demo with random data)
async function fetchStockPrice() {
    const symbol = document.getElementById('stock-symbol').value.toUpperCase();
    const resultDiv = document.getElementById('stock-result');
    resultDiv.innerHTML = '<div class="loading"></div> Fetching data...';
    
    // Simulated stock data (in production, use Alpha Vantage or similar API)
    setTimeout(() => {
        const price = (Math.random() * 500 + 100).toFixed(2);
        const change = (Math.random() * 10 - 5).toFixed(2);
        const changeClass = change >= 0 ? 'success' : 'error';
        
        resultDiv.className = `result-box ${changeClass}`;
        resultDiv.innerHTML = `
            <strong>${symbol}</strong><br>
            💵 Price: $${price}<br>
            📊 Change: ${change}%<br>
            📈 Volume: ${(Math.random() * 10000000).toFixed(0).toLocaleString()}<br>
            <small>Note: Demo data. Use Alpha Vantage API for real data.</small>
        `;
    }, 1000);
}

// Fetch Forex Rate
async function fetchForexRate() {
    const from = document.getElementById('forex-from').value;
    const to = document.getElementById('forex-to').value;
    const resultDiv = document.getElementById('forex-result');
    resultDiv.innerHTML = '<div class="loading"></div> Fetching data...';
    
    try {
        const response = await fetch(`https://api.exchangerate-api.com/v4/latest/${from}`);
        const data = await response.json();
        const rate = data.rates[to];
        
        resultDiv.className = 'result-box success';
        resultDiv.innerHTML = `
            <strong>${from} to ${to}</strong><br>
            💱 Exchange Rate: ${rate.toFixed(4)}<br>
            💵 1 ${from} = ${rate.toFixed(4)} ${to}<br>
            💰 100 ${from} = ${(rate * 100).toFixed(2)} ${to}<br>
            <small>Last updated: ${new Date(data.time_last_updated * 1000).toLocaleString()}</small>
        `;
    } catch (error) {
        resultDiv.className = 'result-box error';
        resultDiv.innerHTML = `❌ Error: ${error.message}`;
    }
}

// Simulate Payment Gateway
function simulatePayment() {
    const amount = document.getElementById('payment-amount').value;
    const resultDiv = document.getElementById('payment-result');
    resultDiv.innerHTML = '<div class="loading"></div> Processing payment...';
    
    setTimeout(() => {
        const transactionId = 'TXN' + Math.random().toString(36).substr(2, 9).toUpperCase();
        resultDiv.className = 'result-box success';
        resultDiv.innerHTML = `
            ✅ <strong>Payment Successful!</strong><br>
            💰 Amount: ₹${parseFloat(amount).toLocaleString()}<br>
            🔖 Transaction ID: ${transactionId}<br>
            📅 Date: ${new Date().toLocaleString()}<br>
            <small>Demo payment gateway simulation</small>
        `;
    }, 2000);
}

// Calculator Functions

// EMI Calculator
function calculateEMI() {
    const principal = parseFloat(document.getElementById('emi-principal').value);
    const rate = parseFloat(document.getElementById('emi-rate').value) / 12 / 100;
    const tenure = parseFloat(document.getElementById('emi-tenure').value);
    
    const emi = (principal * rate * Math.pow(1 + rate, tenure)) / (Math.pow(1 + rate, tenure) - 1);
    const totalAmount = emi * tenure;
    const totalInterest = totalAmount - principal;
    
    const resultDiv = document.getElementById('emi-result');
    resultDiv.className = 'result-box success';
    resultDiv.innerHTML = `
        <strong>EMI Calculation Results</strong><br>
        💰 Monthly EMI: ₹${emi.toFixed(2).toLocaleString()}<br>
        📊 Total Amount: ₹${totalAmount.toFixed(2).toLocaleString()}<br>
        💸 Total Interest: ₹${totalInterest.toFixed(2).toLocaleString()}<br>
        📈 Principal: ₹${principal.toLocaleString()}
    `;
}

// Savings Calculator
function calculateSavings() {
    const monthly = parseFloat(document.getElementById('savings-monthly').value);
    const rate = parseFloat(document.getElementById('savings-rate').value) / 12 / 100;
    const years = parseFloat(document.getElementById('savings-years').value);
    const months = years * 12;
    
    const futureValue = monthly * (((Math.pow(1 + rate, months)) - 1) / rate) * (1 + rate);
    const invested = monthly * months;
    const returns = futureValue - invested;
    
    const resultDiv = document.getElementById('savings-result');
    resultDiv.className = 'result-box success';
    resultDiv.innerHTML = `
        <strong>Savings Projection</strong><br>
        💰 Future Value: ₹${futureValue.toFixed(2).toLocaleString()}<br>
        📊 Total Invested: ₹${invested.toLocaleString()}<br>
        💸 Returns: ₹${returns.toFixed(2).toLocaleString()}<br>
        📈 Return %: ${((returns / invested) * 100).toFixed(2)}%
    `;
}

// Robo-Advisor
function getRoboAdvice() {
    const age = parseInt(document.getElementById('robo-age').value);
    const risk = document.getElementById('robo-risk').value;
    const amount = parseFloat(document.getElementById('robo-amount').value);
    
    let allocation = {};
    
    if (risk === 'conservative') {
        allocation = { equity: 30, debt: 50, gold: 10, cash: 10 };
    } else if (risk === 'moderate') {
        allocation = { equity: 50, debt: 30, gold: 10, cash: 10 };
    } else {
        allocation = { equity: 70, debt: 20, gold: 5, cash: 5 };
    }
    
    // Adjust for age
    if (age > 50) {
        allocation.equity -= 10;
        allocation.debt += 10;
    }
    
    const resultDiv = document.getElementById('robo-result');
    resultDiv.className = 'result-box success';
    resultDiv.innerHTML = `
        <strong>Recommended Portfolio Allocation</strong><br>
        📊 Risk Profile: ${risk.toUpperCase()}<br>
        💰 Investment: ₹${amount.toLocaleString()}<br><br>
        <strong>Asset Allocation:</strong><br>
        📈 Equity: ${allocation.equity}% (₹${(amount * allocation.equity / 100).toLocaleString()})<br>
        📉 Debt: ${allocation.debt}% (₹${(amount * allocation.debt / 100).toLocaleString()})<br>
        🥇 Gold: ${allocation.gold}% (₹${(amount * allocation.gold / 100).toLocaleString()})<br>
        💵 Cash: ${allocation.cash}% (₹${(amount * allocation.cash / 100).toLocaleString()})
    `;
}

// Blockchain Functions

async function fetchEthereumStats() {
    const resultDiv = document.getElementById('eth-stats');
    resultDiv.innerHTML = '<div class="loading"></div> Fetching Ethereum stats...';
    
    try {
        const response = await fetch('https://api.coingecko.com/api/v3/coins/ethereum');
        const data = await response.json();
        
        resultDiv.className = 'result-box success';
        resultDiv.innerHTML = `
            <strong>Ethereum Network</strong><br>
            💰 Price: $${data.market_data.current_price.usd.toLocaleString()}<br>
            📊 Market Cap: $${(data.market_data.market_cap.usd / 1e9).toFixed(2)}B<br>
            📈 24h Volume: $${(data.market_data.total_volume.usd / 1e9).toFixed(2)}B<br>
            🔄 24h Change: ${data.market_data.price_change_percentage_24h.toFixed(2)}%
        `;
    } catch (error) {
        resultDiv.className = 'result-box error';
        resultDiv.innerHTML = `❌ Error: ${error.message}`;
    }
}

function fetchLatestBlock() {
    const resultDiv = document.getElementById('block-info');
    resultDiv.innerHTML = '<div class="loading"></div> Fetching block data...';
    
    // Simulated block data
    setTimeout(() => {
        const blockNumber = Math.floor(Math.random() * 1000000) + 18000000;
        const timestamp = new Date();
        
        resultDiv.className = 'result-box success';
        resultDiv.innerHTML = `
            <strong>Latest Block Info</strong><br>
            🔢 Block Number: ${blockNumber.toLocaleString()}<br>
            ⏰ Timestamp: ${timestamp.toLocaleString()}<br>
            📦 Transactions: ${Math.floor(Math.random() * 200) + 50}<br>
            ⛽ Gas Used: ${(Math.random() * 30000000).toFixed(0).toLocaleString()}<br>
            <small>Demo data. Use Etherscan API for real data.</small>
        `;
    }, 1000);
}

function fetchContractData() {
    const address = document.getElementById('contract-address').value;
    const resultDiv = document.getElementById('contract-result');
    
    if (!address) {
        resultDiv.className = 'result-box error';
        resultDiv.innerHTML = '❌ Please enter a contract address';
        return;
    }
    
    resultDiv.innerHTML = '<div class="loading"></div> Querying contract...';
    
    setTimeout(() => {
        resultDiv.className = 'result-box success';
        resultDiv.innerHTML = `
            <strong>Smart Contract Info</strong><br>
            📝 Address: ${address.substring(0, 10)}...${address.substring(address.length - 8)}<br>
            💰 Balance: ${(Math.random() * 1000).toFixed(4)} ETH<br>
            📊 Transactions: ${Math.floor(Math.random() * 10000)}<br>
            ✅ Verified: Yes<br>
            <small>Demo data. Use Web3.py for real contract interaction.</small>
        `;
    }, 1000);
}

// Case Study Details
function showCaseStudyDetails(company) {
    const modal = document.getElementById('modal');
    const modalBody = document.getElementById('modal-body');
    
    const details = {
        phonepe: {
            title: 'PhonePe: Python-Driven Analytics Platform',
            content: `
                <h2>PhonePe Analytics & Fraud Detection</h2>
                <h3>Overview</h3>
                <p>PhonePe processes over 2 billion transactions monthly, making it India's largest UPI platform.</p>
                
                <h3>Python Stack</h3>
                <ul>
                    <li><strong>Data Processing:</strong> Apache Spark with PySpark for distributed computing</li>
                    <li><strong>Machine Learning:</strong> scikit-learn, TensorFlow for fraud detection</li>
                    <li><strong>Data Analysis:</strong> Pandas, NumPy for financial analytics</li>
                    <li><strong>Visualization:</strong> Matplotlib, Plotly for dashboards</li>
                    <li><strong>Real-time Processing:</strong> Apache Kafka with Python consumers</li>
                </ul>
                
                <h3>Key Implementations</h3>
                <ul>
                    <li>Real-time fraud detection using ML models (99.9% accuracy)</li>
                    <li>Transaction pattern analysis for risk scoring</li>
                    <li>Customer segmentation for personalized offers</li>
                    <li>Predictive analytics for transaction volume forecasting</li>
                </ul>
                
                <h3>Impact</h3>
                <p>Reduced fraud by 85%, improved transaction success rate to 99.5%</p>
            `
        },
        icici: {
            title: 'ICICI Bank: AI-Powered Banking Solutions',
            content: `
                <h2>ICICI Bank Digital Labs</h2>
                <h3>Overview</h3>
                <p>ICICI Bank's digital transformation powered by Python and AI.</p>
                
                <h3>Python Applications</h3>
                <ul>
                    <li><strong>Credit Risk Modeling:</strong> XGBoost, LightGBM for loan approvals</li>
                    <li><strong>Chatbot (iPal):</strong> NLTK, spaCy for natural language processing</li>
                    <li><strong>Portfolio Optimization:</strong> SciPy, cvxpy for investment strategies</li>
                    <li><strong>Customer Analytics:</strong> K-means clustering for segmentation</li>
                </ul>
                
                <h3>Key Features</h3>
                <ul>
                    <li>Automated loan approval in under 60 seconds</li>
                    <li>AI chatbot handling 10M+ queries monthly</li>
                    <li>Personalized investment recommendations</li>
                    <li>Real-time credit scoring</li>
                </ul>
                
                <h3>Results</h3>
                <p>40% reduction in processing time, 60% improvement in customer satisfaction</p>
            `
        },
        betterment: {
            title: 'Betterment: Robo-Advisory Platform',
            content: `
                <h2>Betterment: Automated Investment Management</h2>
                <h3>Overview</h3>
                <p>$33 billion in assets under management, serving 700,000+ customers.</p>
                
                <h3>Python Infrastructure</h3>
                <ul>
                    <li><strong>Backend:</strong> Django framework for web application</li>
                    <li><strong>Portfolio Management:</strong> NumPy, SciPy for optimization</li>
                    <li><strong>Tax Optimization:</strong> Custom Python algorithms for tax-loss harvesting</li>
                    <li><strong>Backtesting:</strong> Zipline for strategy validation</li>
                    <li><strong>Data Pipeline:</strong> Apache Airflow for workflow management</li>
                </ul>
                
                <h3>Core Algorithms</h3>
                <ul>
                    <li>Modern Portfolio Theory (MPT) implementation</li>
                    <li>Automated rebalancing algorithms</li>
                    <li>Tax-loss harvesting (saves avg. 0.77% annually)</li>
                    <li>Goal-based investing strategies</li>
                </ul>
                
                <h3>Technology Impact</h3>
                <p>Democratized wealth management, reduced fees by 80% vs traditional advisors</p>
            `
        },
        wealthfront: {
            title: 'Wealthfront: Automated Investing Platform',
            content: `
                <h2>Wealthfront: Python-Powered Wealth Management</h2>
                <h3>Overview</h3>
                <p>$27 billion AUM, pioneering automated investment management.</p>
                
                <h3>Python Stack</h3>
                <ul>
                    <li><strong>Quantitative Analysis:</strong> QuantLib-Python for financial modeling</li>
                    <li><strong>Risk Management:</strong> NumPy, Pandas for risk parity strategies</li>
                    <li><strong>Optimization:</strong> cvxopt for portfolio optimization</li>
                    <li><strong>Backtesting:</strong> Custom Python framework</li>
                    <li><strong>Data Science:</strong> scikit-learn for predictive models</li>
                </ul>
                
                <h3>Innovative Features</h3>
                <ul>
                    <li>Risk Parity portfolio construction</li>
                    <li>Direct indexing for tax efficiency</li>
                    <li>Smart Beta strategies</li>
                    <li>Automated financial planning</li>
                </ul>
                
                <h3>Performance</h3>
                <p>Average tax alpha of 1.5%, outperforming traditional advisors by 2-3% annually</p>
            `
        }
    };
    
    const detail = details[company];
    modalBody.innerHTML = detail.content;
    modal.style.display = 'block';
}

function closeModal() {
    document.getElementById('modal').style.display = 'none';
}

// Visualization Functions
async function loadStockChart() {
    const chartDiv = document.getElementById('stock-chart');
    chartDiv.innerHTML = '<div class="loading"></div> Generating chart...';
    
    try {
        const response = await fetch('http://localhost:5000/api/stock-chart');
        const data = await response.json();
        chartDiv.innerHTML = `<img src="data:image/png;base64,${data.image}" alt="Stock Chart">`;
        makeChartClickable('stock-chart', 'Stock Price Trends');
    } catch (error) {
        chartDiv.innerHTML = `❌ Error: Make sure Python backend is running. ${error.message}`;
    }
}

async function loadPortfolioChart() {
    const chartDiv = document.getElementById('portfolio-chart');
    chartDiv.innerHTML = '<div class="loading"></div> Generating chart...';
    
    try {
        const response = await fetch('http://localhost:5000/api/portfolio-chart');
        const data = await response.json();
        chartDiv.innerHTML = `<img src="data:image/png;base64,${data.image}" alt="Portfolio Chart">`;
        makeChartClickable('portfolio-chart', 'Portfolio Allocation');
    } catch (error) {
        chartDiv.innerHTML = `❌ Error: Make sure Python backend is running. ${error.message}`;
    }
}

async function loadCryptoChart() {
    const chartDiv = document.getElementById('crypto-chart');
    chartDiv.innerHTML = '<div class="loading"></div> Generating chart...';
    
    try {
        const response = await fetch('http://localhost:5000/api/crypto-chart');
        const data = await response.json();
        chartDiv.innerHTML = `<img src="data:image/png;base64,${data.image}" alt="Crypto Chart">`;
        makeChartClickable('crypto-chart', 'Crypto Market Analysis');
    } catch (error) {
        chartDiv.innerHTML = `❌ Error: Make sure Python backend is running. ${error.message}`;
    }
}

// New Chart Functions
async function loadRiskReturnChart() {
    const chartDiv = document.getElementById('risk-return-chart');
    chartDiv.innerHTML = '<div class="loading"></div> Generating chart...';
    
    try {
        const response = await fetch('http://localhost:5000/api/risk-return-chart');
        const data = await response.json();
        chartDiv.innerHTML = `<img src="data:image/png;base64,${data.image}" alt="Risk Return Chart">`;
        makeChartClickable('risk-return-chart', 'Risk vs Return Analysis');
    } catch (error) {
        chartDiv.innerHTML = `❌ Error: Make sure Python backend is running. ${error.message}`;
    }
}

async function loadMarketSentimentChart() {
    const chartDiv = document.getElementById('market-sentiment-chart');
    chartDiv.innerHTML = '<div class="loading"></div> Generating chart...';
    
    try {
        const response = await fetch('http://localhost:5000/api/market-sentiment-chart');
        const data = await response.json();
        chartDiv.innerHTML = `<img src="data:image/png;base64,${data.image}" alt="Market Sentiment Chart">`;
        makeChartClickable('market-sentiment-chart', 'Market Sentiment Heatmap');
    } catch (error) {
        chartDiv.innerHTML = `❌ Error: Make sure Python backend is running. ${error.message}`;
    }
}

async function loadIncomeExpenseChart() {
    const chartDiv = document.getElementById('income-expense-chart');
    chartDiv.innerHTML = '<div class="loading"></div> Generating chart...';
    
    try {
        const response = await fetch('http://localhost:5000/api/income-expense-chart');
        const data = await response.json();
        chartDiv.innerHTML = `<img src="data:image/png;base64,${data.image}" alt="Income Expense Chart">`;
        makeChartClickable('income-expense-chart', 'Income vs Expense Breakdown');
    } catch (error) {
        chartDiv.innerHTML = `❌ Error: Make sure Python backend is running. ${error.message}`;
    }
}

// API Demos Charts
async function loadCryptoPriceChart() {
    const chartDiv = document.getElementById('crypto-price-chart');
    chartDiv.innerHTML = '<div class="loading"></div> Generating chart...';
    
    try {
        const response = await fetch('http://localhost:5000/api/crypto-price-chart');
        const data = await response.json();
        chartDiv.innerHTML = `<img src="data:image/png;base64,${data.image}" alt="Crypto Price Chart">`;
        makeChartClickable('crypto-price-chart', 'Cryptocurrency Prices');
    } catch (error) {
        chartDiv.innerHTML = `❌ Error loading chart. ${error.message}`;
    }
}

async function loadStockDataChart() {
    const chartDiv = document.getElementById('stock-data-chart');
    chartDiv.innerHTML = '<div class="loading"></div> Generating chart...';
    
    try {
        const response = await fetch('http://localhost:5000/api/stock-data-chart');
        const data = await response.json();
        chartDiv.innerHTML = `<img src="data:image/png;base64,${data.image}" alt="Stock Data Chart">`;
        makeChartClickable('stock-data-chart', 'Stock Market Data');
    } catch (error) {
        chartDiv.innerHTML = `❌ Error loading chart. ${error.message}`;
    }
}

async function loadForexChart() {
    const chartDiv = document.getElementById('forex-chart');
    chartDiv.innerHTML = '<div class="loading"></div> Generating chart...';
    
    try {
        const response = await fetch('http://localhost:5000/api/forex-chart');
        const data = await response.json();
        chartDiv.innerHTML = `<img src="data:image/png;base64,${data.image}" alt="Forex Chart">`;
        makeChartClickable('forex-chart', 'Forex Exchange Rates');
    } catch (error) {
        chartDiv.innerHTML = `❌ Error loading chart. ${error.message}`;
    }
}

async function loadPaymentChart() {
    const chartDiv = document.getElementById('payment-chart');
    chartDiv.innerHTML = '<div class="loading"></div> Generating chart...';
    
    try {
        const response = await fetch('http://localhost:5000/api/payment-chart');
        const data = await response.json();
        chartDiv.innerHTML = `<img src="data:image/png;base64,${data.image}" alt="Payment Chart">`;
        makeChartClickable('payment-chart', 'Payment Gateway Demo');
    } catch (error) {
        chartDiv.innerHTML = `❌ Error loading chart. ${error.message}`;
    }
}

// Robo-Advisor Chart
async function loadRoboAdviceChart() {
    const chartDiv = document.getElementById('robo-chart');
    chartDiv.innerHTML = '<div class="loading"></div> Generating chart...';
    
    try {
        const response = await fetch('http://localhost:5000/api/robo-advice-chart');
        const data = await response.json();
        chartDiv.innerHTML = `<img src="data:image/png;base64,${data.image}" alt="Robo Advice Chart">`;
        makeChartClickable('robo-chart', 'Robo-Advisor Portfolio');
    } catch (error) {
        chartDiv.innerHTML = `❌ Error loading chart. ${error.message}`;
    }
}

// Blockchain Charts
async function loadEthereumChart() {
    const chartDiv = document.getElementById('ethereum-chart');
    chartDiv.innerHTML = '<div class="loading"></div> Generating chart...';
    
    try {
        const response = await fetch('http://localhost:5000/api/ethereum-chart');
        const data = await response.json();
        chartDiv.innerHTML = `<img src="data:image/png;base64,${data.image}" alt="Ethereum Chart">`;
        makeChartClickable('ethereum-chart', 'Ethereum Network Stats');
    } catch (error) {
        chartDiv.innerHTML = `❌ Error loading chart. ${error.message}`;
    }
}

async function loadBlockChart() {
    const chartDiv = document.getElementById('block-chart');
    chartDiv.innerHTML = '<div class="loading"></div> Generating chart...';
    
    try {
        const response = await fetch('http://localhost:5000/api/block-chart');
        const data = await response.json();
        chartDiv.innerHTML = `<img src="data:image/png;base64,${data.image}" alt="Block Chart">`;
        makeChartClickable('block-chart', 'Latest Block Information');
    } catch (error) {
        chartDiv.innerHTML = `❌ Error loading chart. ${error.message}`;
    }
}

// Case Study Charts
async function loadCaseStudyChart(company) {
    const chartDivId = company + '-chart';
    const chartDiv = document.getElementById(chartDivId);
    
    if (!chartDiv) {
        console.error('Chart container not found: ' + chartDivId);
        return;
    }
    
    chartDiv.innerHTML = '<div class="loading"></div> Generating chart...';
    
    try {
        const response = await fetch(`http://localhost:5000/api/case-study-chart/${company}`);
        const data = await response.json();
        chartDiv.innerHTML = `<img src="data:image/png;base64,${data.image}" alt="${company} Chart">`;
        makeChartClickable(chartDivId, company.toUpperCase() + ' Analytics');
    } catch (error) {
        chartDiv.innerHTML = `❌ Error loading chart. ${error.message}`;
    }
}

// Graph Modal Functions
function openGraphModal(imageSource, title = 'Chart') {
    const modal = document.getElementById('graph-modal');
    const modalImage = document.getElementById('graph-modal-image');
    const modalTitle = document.getElementById('graph-modal-title');
    
    modalImage.src = imageSource;
    modalTitle.textContent = title;
    modal.style.display = 'block';
}

function closeGraphModal() {
    const modal = document.getElementById('graph-modal');
    modal.style.display = 'none';
}

// Add click handlers to all chart images
function makeChartClickable(chartContainerId, title = 'Chart') {
    const chartDiv = document.getElementById(chartContainerId);
    if (chartDiv) {
        chartDiv.addEventListener('click', function(e) {
            if (e.target.tagName === 'IMG') {
                openGraphModal(e.target.src, title);
            }
        });
    }
}

// Close modal when clicking outside
window.onclick = function(event) {
    const modal = document.getElementById('modal');
    const graphModal = document.getElementById('graph-modal');
    
    if (event.target == modal) {
        modal.style.display = 'none';
    }
    if (event.target == graphModal) {
        graphModal.style.display = 'none';
    }
}

