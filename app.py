from flask import Flask, jsonify, send_from_directory
from flask_cors import CORS
import matplotlib
matplotlib.use('Agg')  # Use non-interactive backend
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from datetime import datetime, timedelta
import io
import base64
import json

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Serve static files
@app.route('/')
def index():
    return send_from_directory('.', 'index.html')

@app.route('/<path:path>')
def serve_static(path):
    return send_from_directory('.', path)

# Helper function to convert plot to base64
def fig_to_base64(fig):
    img = io.BytesIO()
    fig.savefig(img, format='png', bbox_inches='tight', dpi=100)
    img.seek(0)
    return base64.b64encode(img.getvalue()).decode()

# Stock Price Chart
@app.route('/api/stock-chart')
def stock_chart():
    # Generate sample stock data
    dates = pd.date_range(end=datetime.now(), periods=90, freq='D')
    
    # Simulate stock prices with realistic movement
    np.random.seed(42)
    price = 100
    prices = [price]
    
    for _ in range(89):
        change = np.random.normal(0.001, 0.02)  # Mean return 0.1%, volatility 2%
        price = price * (1 + change)
        prices.append(price)
    
    # Create the plot
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.plot(dates, prices, linewidth=2, color='#2563eb', label='Stock Price')
    
    # Add moving averages
    ma20 = pd.Series(prices).rolling(window=20).mean()
    ma50 = pd.Series(prices).rolling(window=50).mean()
    
    ax.plot(dates, ma20, linewidth=1.5, color='#f59e0b', label='20-day MA', linestyle='--')
    ax.plot(dates, ma50, linewidth=1.5, color='#10b981', label='50-day MA', linestyle='--')
    
    ax.set_title('Stock Price Trend Analysis (90 Days)', fontsize=16, fontweight='bold')
    ax.set_xlabel('Date', fontsize=12)
    ax.set_ylabel('Price ($)', fontsize=12)
    ax.legend(loc='best')
    ax.grid(True, alpha=0.3)
    
    # Format x-axis
    fig.autofmt_xdate()
    
    plt.tight_layout()
    
    # Convert to base64
    img_base64 = fig_to_base64(fig)
    plt.close(fig)
    
    return jsonify({'image': img_base64})

# Portfolio Allocation Chart
@app.route('/api/portfolio-chart')
def portfolio_chart():
    # Portfolio allocation data
    categories = ['Equity', 'Debt', 'Gold', 'Real Estate', 'Cash']
    values = [45, 25, 10, 15, 5]
    colors = ['#2563eb', '#10b981', '#f59e0b', '#7c3aed', '#64748b']
    
    # Create pie chart
    fig, ax = plt.subplots(figsize=(10, 8))
    wedges, texts, autotexts = ax.pie(values, labels=categories, autopct='%1.1f%%',
                                        colors=colors, startangle=90,
                                        textprops={'fontsize': 12, 'weight': 'bold'})
    
    # Enhance the appearance
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontsize(11)
    
    ax.set_title('Recommended Portfolio Allocation', fontsize=16, fontweight='bold', pad=20)
    
    # Add legend with values
    legend_labels = [f'{cat}: ₹{val}K' for cat, val in zip(categories, values)]
    ax.legend(legend_labels, loc='center left', bbox_to_anchor=(1, 0, 0.5, 1))
    
    plt.tight_layout()
    
    # Convert to base64
    img_base64 = fig_to_base64(fig)
    plt.close(fig)
    
    return jsonify({'image': img_base64})

# Cryptocurrency Market Analysis
@app.route('/api/crypto-chart')
def crypto_chart():
    # Generate sample crypto data for multiple cryptocurrencies
    dates = pd.date_range(end=datetime.now(), periods=30, freq='D')
    
    # Simulate prices for different cryptos
    np.random.seed(42)
    
    cryptos = {
        'Bitcoin': {'start': 45000, 'volatility': 0.03, 'color': '#f7931a'},
        'Ethereum': {'start': 3000, 'volatility': 0.04, 'color': '#627eea'},
        'Cardano': {'start': 0.5, 'volatility': 0.05, 'color': '#0033ad'},
    }
    
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 10))
    
    # Price trends
    for crypto_name, config in cryptos.items():
        price = config['start']
        prices = [price]
        
        for _ in range(29):
            change = np.random.normal(0.002, config['volatility'])
            price = price * (1 + change)
            prices.append(price)
        
        # Normalize for comparison
        normalized = [(p / prices[0] - 1) * 100 for p in prices]
        ax1.plot(dates, normalized, linewidth=2, label=crypto_name, color=config['color'])
    
    ax1.set_title('Cryptocurrency Performance Comparison (30 Days)', fontsize=14, fontweight='bold')
    ax1.set_xlabel('Date', fontsize=11)
    ax1.set_ylabel('Return (%)', fontsize=11)
    ax1.legend(loc='best')
    ax1.grid(True, alpha=0.3)
    ax1.axhline(y=0, color='black', linestyle='-', linewidth=0.5)
    
    # Volume analysis (simulated)
    crypto_names = list(cryptos.keys())
    volumes = [np.random.randint(5000, 15000) for _ in crypto_names]
    
    bars = ax2.bar(crypto_names, volumes, color=[cryptos[c]['color'] for c in crypto_names])
    ax2.set_title('24-Hour Trading Volume (Million $)', fontsize=14, fontweight='bold')
    ax2.set_ylabel('Volume (M$)', fontsize=11)
    ax2.grid(True, alpha=0.3, axis='y')
    
    # Add value labels on bars
    for bar in bars:
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height,
                f'${height}M', ha='center', va='bottom', fontweight='bold')
    
    # Format x-axis for first subplot
    fig.autofmt_xdate()
    
    plt.tight_layout()
    
    # Convert to base64
    img_base64 = fig_to_base64(fig)
    plt.close(fig)
    
    return jsonify({'image': img_base64})

# EMI Breakdown Chart
@app.route('/api/emi-breakdown')
def emi_breakdown():
    principal = 1000000
    rate = 8.5 / 12 / 100
    tenure = 240
    
    # Calculate EMI
    emi = (principal * rate * (1 + rate)**tenure) / ((1 + rate)**tenure - 1)
    
    # Calculate principal and interest breakdown over time
    months = []
    principal_paid = []
    interest_paid = []
    balance = principal
    
    for month in range(1, min(tenure + 1, 61)):  # Show first 60 months
        interest = balance * rate
        principal_payment = emi - interest
        balance -= principal_payment
        
        months.append(month)
        principal_paid.append(principal_payment)
        interest_paid.append(interest)
    
    # Create stacked area chart
    fig, ax = plt.subplots(figsize=(10, 6))
    
    ax.fill_between(months, 0, principal_paid, alpha=0.7, color='#10b981', label='Principal')
    ax.fill_between(months, principal_paid, 
                     [p + i for p, i in zip(principal_paid, interest_paid)],
                     alpha=0.7, color='#ef4444', label='Interest')
    
    ax.set_title('EMI Breakdown: Principal vs Interest (First 5 Years)', 
                 fontsize=14, fontweight='bold')
    ax.set_xlabel('Month', fontsize=11)
    ax.set_ylabel('Amount (₹)', fontsize=11)
    ax.legend(loc='best')
    ax.grid(True, alpha=0.3)
    
    plt.tight_layout()
    
    # Convert to base64
    img_base64 = fig_to_base64(fig)
    plt.close(fig)
    
    return jsonify({'image': img_base64})

# Savings Growth Chart
@app.route('/api/savings-growth')
def savings_growth():
    monthly = 5000
    rate = 12 / 12 / 100
    years = 20
    
    year_labels = []
    invested_values = []
    total_values = []
    
    for year in range(1, years + 1):
        months = year * 12
        invested = monthly * months
        future_value = monthly * (((1 + rate)**months - 1) / rate) * (1 + rate)
        
        year_labels.append(f'Year {year}')
        invested_values.append(invested)
        total_values.append(future_value)
    
    # Create the chart
    fig, ax = plt.subplots(figsize=(12, 6))
    
    x = np.arange(len(year_labels))
    width = 0.35
    
    bars1 = ax.bar(x - width/2, invested_values, width, label='Amount Invested', 
                   color='#2563eb', alpha=0.8)
    bars2 = ax.bar(x + width/2, total_values, width, label='Total Value', 
                   color='#10b981', alpha=0.8)
    
    ax.set_title('Savings Growth Over Time (SIP)', fontsize=14, fontweight='bold')
    ax.set_xlabel('Time Period', fontsize=11)
    ax.set_ylabel('Amount (₹)', fontsize=11)
    ax.set_xticks(x[::2])  # Show every 2nd year
    ax.set_xticklabels(year_labels[::2], rotation=45)
    ax.legend(loc='best')
    ax.grid(True, alpha=0.3, axis='y')
    
    # Format y-axis to show values in lakhs
    ax.yaxis.set_major_formatter(plt.FuncFormatter(lambda x, p: f'₹{x/100000:.1f}L'))
    
    plt.tight_layout()
    
    # Convert to base64
    img_base64 = fig_to_base64(fig)
    plt.close(fig)
    
    return jsonify({'image': img_base64})

# Risk-Return Scatter Plot
@app.route('/api/risk-return-chart')
def risk_return_chart():
    # Asset data with risk (volatility) and expected return
    assets = {
        'Treasury Bills': {'risk': 0.5, 'return': 5.5, 'color': '#2563eb', 'size': 100},
        'Bonds': {'risk': 2.0, 'return': 6.5, 'color': '#10b981', 'size': 150},
        'Large Cap': {'risk': 8.0, 'return': 12.0, 'color': '#f59e0b', 'size': 200},
        'Mid Cap': {'risk': 12.0, 'return': 15.0, 'color': '#7c3aed', 'size': 180},
        'Small Cap': {'risk': 16.0, 'return': 18.0, 'color': '#ef4444', 'size': 160},
        'Emerging Markets': {'risk': 14.0, 'return': 16.0, 'color': '#06b6d4', 'size': 170},
        'Crypto': {'risk': 25.0, 'return': 35.0, 'color': '#f97316', 'size': 120},
        'Real Estate': {'risk': 6.0, 'return': 9.0, 'color': '#8b5cf6', 'size': 190},
    }
    
    fig, ax = plt.subplots(figsize=(12, 7))
    
    for asset_name, config in assets.items():
        ax.scatter(config['risk'], config['return'], 
                  s=config['size']*3, alpha=0.6, color=config['color'],
                  label=asset_name, edgecolors='black', linewidth=1.5)
        # Add labels to points
        ax.annotate(asset_name, (config['risk'], config['return']),
                   xytext=(5, 5), textcoords='offset points', fontsize=9, fontweight='bold')
    
    ax.set_xlabel('Risk (Volatility %)', fontsize=12, fontweight='bold')
    ax.set_ylabel('Expected Return (%)', fontsize=12, fontweight='bold')
    ax.set_title('Risk vs Return: Asset Class Comparison', fontsize=16, fontweight='bold', pad=20)
    ax.grid(True, alpha=0.3)
    ax.set_xlim(-1, 28)
    ax.set_ylim(3, 38)
    
    # Add efficient frontier line
    risk_range = np.linspace(0.5, 25, 100)
    frontier = 3 + 1.2 * risk_range
    ax.plot(risk_range, frontier, 'k--', linewidth=2, alpha=0.5, label='Efficient Frontier')
    
    ax.legend(loc='upper left', fontsize=9, framealpha=0.9)
    
    plt.tight_layout()
    
    # Convert to base64
    img_base64 = fig_to_base64(fig)
    plt.close(fig)
    
    return jsonify({'image': img_base64})

# Market Sentiment Heatmap
@app.route('/api/market-sentiment-chart')
def market_sentiment_chart():
    # Sector performance data
    sectors = ['Technology', 'Healthcare', 'Finance', 'Energy', 'Retail', 'Utilities']
    timeframes = ['1 Week', '1 Month', '3 Months', '6 Months', '1 Year']
    
    # Performance data (returns in %)
    np.random.seed(42)
    data = np.array([
        [5.2, 8.3, 15.6, 18.2, 22.5],
        [3.1, 5.8, 12.4, 14.9, 19.2],
        [-2.1, 2.5, 8.3, 12.1, 16.8],
        [-8.5, -3.2, 4.5, 9.3, 12.5],
        [1.5, 4.2, 10.5, 13.8, 17.3],
        [-1.2, 1.8, 5.2, 7.6, 10.4]
    ])
    
    fig, ax = plt.subplots(figsize=(10, 7))
    
    # Create heatmap
    im = ax.imshow(data, cmap='RdYlGn', aspect='auto', vmin=-10, vmax=25)
    
    # Set ticks and labels
    ax.set_xticks(np.arange(len(timeframes)))
    ax.set_yticks(np.arange(len(sectors)))
    ax.set_xticklabels(timeframes)
    ax.set_yticklabels(sectors)
    
    # Rotate the tick labels
    plt.setp(ax.get_xticklabels(), rotation=45, ha="right", rotation_mode="anchor")
    
    # Add text annotations
    for i in range(len(sectors)):
        for j in range(len(timeframes)):
            value = data[i, j]
            color = 'white' if abs(value) > 12 else 'black'
            text = ax.text(j, i, f'{value:.1f}%', ha="center", va="center",
                          color=color, fontweight='bold', fontsize=10)
    
    ax.set_title('Market Sentiment Heatmap: Sector Performance Analysis', 
                fontsize=14, fontweight='bold', pad=20)
    ax.set_xlabel('Time Period', fontsize=12, fontweight='bold')
    ax.set_ylabel('Sector', fontsize=12, fontweight='bold')
    
    # Add colorbar
    cbar = plt.colorbar(im, ax=ax)
    cbar.set_label('Return (%)', fontsize=11, fontweight='bold')
    
    plt.tight_layout()
    
    # Convert to base64
    img_base64 = fig_to_base64(fig)
    plt.close(fig)
    
    return jsonify({'image': img_base64})

# Income vs Expense Breakdown
@app.route('/api/income-expense-chart')
def income_expense_chart():
    # Monthly financial data
    income_categories = ['Salary', 'Investments', 'Freelance', 'Bonus']
    income_values = [80000, 15000, 5000, 10000]
    income_colors = ['#10b981', '#06b6d4', '#8b5cf6', '#f59e0b']
    
    expense_categories = ['Rent', 'Food', 'Transport', 'Entertainment', 'Utilities', 'Savings']
    expense_values = [25000, 8000, 3000, 5000, 2000, 66000]
    expense_colors = ['#ef4444', '#f97316', '#fbbf24', '#ec4899', '#a855f7', '#10b981']
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # Income pie chart
    wedges1, texts1, autotexts1 = ax1.pie(income_values, labels=income_categories, 
                                           autopct='%1.1f%%', colors=income_colors,
                                           startangle=90, textprops={'fontsize': 10})
    for autotext in autotexts1:
        autotext.set_color('white')
        autotext.set_fontweight('bold')
    ax1.set_title('Monthly Income Breakdown\nTotal: ₹1,10,000', fontsize=13, fontweight='bold', pad=15)
    
    # Expense pie chart
    wedges2, texts2, autotexts2 = ax2.pie(expense_values, labels=expense_categories,
                                           autopct='%1.1f%%', colors=expense_colors,
                                           startangle=90, textprops={'fontsize': 10})
    for autotext in autotexts2:
        autotext.set_color('white')
        autotext.set_fontweight('bold')
    ax2.set_title('Monthly Expense Breakdown\nTotal: ₹1,09,000', fontsize=13, fontweight='bold', pad=15)
    
    plt.suptitle('Personal Financial Health Dashboard', fontsize=16, fontweight='bold', y=1.02)
    
    plt.tight_layout()
    
    # Convert to base64
    img_base64 = fig_to_base64(fig)
    plt.close(fig)
    
    return jsonify({'image': img_base64})

# Cryptocurrency Price History Chart
@app.route('/api/crypto-price-chart')
def crypto_price_chart():
    # Generate crypto price history
    dates = pd.date_range(end=datetime.now(), periods=60, freq='D')
    np.random.seed(42)
    
    cryptos = ['Bitcoin', 'Ethereum', 'Cardano', 'Solana']
    colors = ['#f7931a', '#627eea', '#0033ad', '#00d4aa']
    
    fig, ax = plt.subplots(figsize=(12, 6))
    
    for crypto, color in zip(cryptos, colors):
        price = np.random.randint(1000, 50000)
        prices = [price]
        for _ in range(59):
            change = np.random.normal(0.001, 0.015)
            price = price * (1 + change)
            prices.append(price)
        ax.plot(dates, prices, linewidth=2.5, label=crypto, color=color)
    
    ax.set_title('60-Day Cryptocurrency Price Trends', fontsize=14, fontweight='bold')
    ax.set_xlabel('Date', fontsize=11)
    ax.set_ylabel('Price (USD)', fontsize=11)
    ax.legend(loc='best')
    ax.grid(True, alpha=0.3)
    fig.autofmt_xdate()
    plt.tight_layout()
    
    img_base64 = fig_to_base64(fig)
    plt.close(fig)
    return jsonify({'image': img_base64})

# Stock Market Data Chart
@app.route('/api/stock-data-chart')
def stock_data_chart():
    # Generate stock market comparison
    stocks = ['AAPL', 'GOOGL', 'MSFT', 'AMZN', 'TSLA']
    values = [185.25, 142.80, 378.91, 175.43, 248.37]
    changes = [2.5, -1.2, 3.8, 1.5, -2.1]
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    colors = ['#10b981' if x > 0 else '#ef4444' for x in changes]
    bars = ax.bar(stocks, values, color=colors, alpha=0.8, edgecolor='black', linewidth=1.5)
    
    for i, (bar, change) in enumerate(zip(bars, changes)):
        height = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2., height,
                f'${height:.2f}\n({change:+.1f}%)', 
                ha='center', va='bottom', fontweight='bold', fontsize=10)
    
    ax.set_title('Top Tech Stocks - Current Prices', fontsize=14, fontweight='bold')
    ax.set_ylabel('Price (USD)', fontsize=11)
    ax.grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    img_base64 = fig_to_base64(fig)
    plt.close(fig)
    return jsonify({'image': img_base64})

# Forex Exchange Rates Chart
@app.route('/api/forex-chart')
def forex_chart():
    # Currency exchange rates
    currencies = ['USD', 'EUR', 'GBP', 'JPY', 'CNY', 'AUD']
    rates_to_inr = [83.12, 90.45, 104.78, 0.57, 11.65, 54.32]
    
    fig, ax = plt.subplots(figsize=(10, 6))
    
    bars = ax.barh(currencies, rates_to_inr, color=['#2563eb', '#10b981', '#f59e0b', '#7c3aed', '#ef4444', '#06b6d4'])
    
    for bar, rate in zip(bars, rates_to_inr):
        width = bar.get_width()
        ax.text(width, bar.get_y() + bar.get_height()/2.,
                f' ₹{rate:.2f}', va='center', ha='left', fontweight='bold', fontsize=11)
    
    ax.set_title('Exchange Rates to Indian Rupee (INR)', fontsize=14, fontweight='bold')
    ax.set_xlabel('Rate (INR per unit)', fontsize=11)
    ax.grid(True, alpha=0.3, axis='x')
    
    plt.tight_layout()
    img_base64 = fig_to_base64(fig)
    plt.close(fig)
    return jsonify({'image': img_base64})

# Payment Gateway Analytics Chart
@app.route('/api/payment-chart')
def payment_chart():
    # Payment methods usage
    methods = ['Credit Card', 'Debit Card', 'Net Banking', 'Wallet', 'UPI']
    usage = [28, 22, 18, 15, 17]
    colors = ['#2563eb', '#10b981', '#f59e0b', '#7c3aed', '#ef4444']
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 6))
    
    # Pie chart
    wedges, texts, autotexts = ax1.pie(usage, labels=methods, autopct='%1.1f%%',
                                         colors=colors, startangle=90)
    for autotext in autotexts:
        autotext.set_color('white')
        autotext.set_fontweight('bold')
    ax1.set_title('Payment Method Distribution', fontsize=12, fontweight='bold')
    
    # Bar chart for transaction volume
    volumes = [450000, 380000, 290000, 210000, 670000]
    bars = ax2.bar(methods, volumes, color=colors, alpha=0.8)
    for bar, vol in zip(bars, volumes):
        height = bar.get_height()
        ax2.text(bar.get_x() + bar.get_width()/2., height,
                f'{vol/1000:.0f}K', ha='center', va='bottom', fontweight='bold')
    ax2.set_title('Monthly Transaction Volume', fontsize=12, fontweight='bold')
    ax2.set_ylabel('Transactions', fontsize=11)
    ax2.grid(True, alpha=0.3, axis='y')
    
    plt.tight_layout()
    img_base64 = fig_to_base64(fig)
    plt.close(fig)
    return jsonify({'image': img_base64})

# Robo-Advisor Portfolio Chart
@app.route('/api/robo-advice-chart')
def robo_advice_chart():
    # Three risk profiles
    fig, axes = plt.subplots(1, 3, figsize=(14, 5))
    
    portfolios = {
        'Conservative': {'Stocks': 30, 'Bonds': 50, 'Gold': 10, 'Cash': 10},
        'Moderate': {'Stocks': 50, 'Bonds': 30, 'Gold': 12, 'Cash': 8},
        'Aggressive': {'Stocks': 70, 'Bonds': 15, 'Gold': 10, 'Cash': 5}
    }
    
    colors = ['#2563eb', '#10b981', '#f59e0b', '#64748b']
    
    for ax, (profile_name, allocation) in zip(axes, portfolios.items()):
        wedges, texts, autotexts = ax.pie(allocation.values(), labels=allocation.keys(),
                                           autopct='%1.0f%%', colors=colors, startangle=90)
        for autotext in autotexts:
            autotext.set_color('white')
            autotext.set_fontweight('bold')
            autotext.set_fontsize(10)
        ax.set_title(f'{profile_name} Portfolio', fontsize=12, fontweight='bold')
    
    plt.suptitle('Robo-Advisor Portfolio Recommendations', fontsize=14, fontweight='bold', y=1.00)
    plt.tight_layout()
    
    img_base64 = fig_to_base64(fig)
    plt.close(fig)
    return jsonify({'image': img_base64})

# Ethereum Network Stats Chart
@app.route('/api/ethereum-chart')
def ethereum_chart():
    # Ethereum metrics over time
    dates = pd.date_range(end=datetime.now(), periods=30, freq='D')
    np.random.seed(42)
    
    gas_prices = np.random.randint(20, 150, 30)
    transaction_count = np.random.randint(1000000, 1500000, 30)
    
    fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(10, 8))
    
    # Gas prices
    ax1.plot(dates, gas_prices, linewidth=2.5, color='#627eea', marker='o', markersize=6)
    ax1.fill_between(dates, gas_prices, alpha=0.3, color='#627eea')
    ax1.set_title('Ethereum Gas Prices (30 Days)', fontsize=12, fontweight='bold')
    ax1.set_ylabel('Gas Price (Gwei)', fontsize=10)
    ax1.grid(True, alpha=0.3)
    
    # Transaction count
    ax2.bar(dates, transaction_count, color='#06b6d4', alpha=0.8, width=0.8)
    ax2.set_title('Daily Transaction Count', fontsize=12, fontweight='bold')
    ax2.set_xlabel('Date', fontsize=10)
    ax2.set_ylabel('Transactions', fontsize=10)
    ax2.grid(True, alpha=0.3, axis='y')
    
    fig.autofmt_xdate()
    plt.tight_layout()
    
    img_base64 = fig_to_base64(fig)
    plt.close(fig)
    return jsonify({'image': img_base64})

# Block Information Chart
@app.route('/api/block-chart')
def block_chart():
    # Block data analysis
    block_numbers = list(range(17500000, 17500025))
    block_sizes = np.random.randint(20, 100, 25)
    gas_used = np.random.randint(15000000, 30000000, 25)
    
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))
    
    # Block sizes
    ax1.bar(range(25), block_sizes, color='#06b6d4', alpha=0.8)
    ax1.set_title('Block Sizes (KB)', fontsize=12, fontweight='bold')
    ax1.set_xlabel('Block Index', fontsize=10)
    ax1.set_ylabel('Size (KB)', fontsize=10)
    ax1.grid(True, alpha=0.3, axis='y')
    
    # Gas used
    ax2.plot(range(25), [g/1000000 for g in gas_used], linewidth=2.5, color='#f59e0b', marker='s', markersize=6)
    ax2.fill_between(range(25), [g/1000000 for g in gas_used], alpha=0.3, color='#f59e0b')
    ax2.set_title('Gas Used per Block (M)', fontsize=12, fontweight='bold')
    ax2.set_xlabel('Block Index', fontsize=10)
    ax2.set_ylabel('Gas Used (Millions)', fontsize=10)
    ax2.grid(True, alpha=0.3)
    
    plt.tight_layout()
    img_base64 = fig_to_base64(fig)
    plt.close(fig)
    return jsonify({'image': img_base64})

# Case Study Analytics Charts
@app.route('/api/case-study-chart/<company>')
def case_study_chart(company):
    fig, axes = plt.subplots(2, 2, figsize=(12, 10))
    
    if company == 'phonepe':
        # PhonePe metrics
        months = ['Jan', 'Feb', 'Mar', 'Apr', 'May', 'Jun']
        transactions = [180, 210, 250, 290, 320, 380]
        fraud_rate = [0.8, 0.75, 0.7, 0.68, 0.65, 0.62]
        
        axes[0, 0].plot(months, transactions, marker='o', linewidth=2.5, color='#2563eb')
        axes[0, 0].set_title('Monthly Transactions (Millions)', fontweight='bold')
        axes[0, 0].grid(True, alpha=0.3)
        
        axes[0, 1].plot(months, fraud_rate, marker='s', linewidth=2.5, color='#ef4444')
        axes[0, 1].set_title('Fraud Detection Rate (%)', fontweight='bold')
        axes[0, 1].grid(True, alpha=0.3)
        axes[0, 1].set_ylim([0.5, 1.0])
        
    elif company == 'icici':
        # ICICI Bank metrics
        products = ['Credit Risk', 'Customer\nSegmentation', 'Chatbot', 'Portfolio\nOptimization']
        accuracy = [94.2, 88.5, 91.3, 92.8]
        
        axes[0, 0].bar(products, accuracy, color=['#10b981', '#2563eb', '#f59e0b', '#7c3aed'], alpha=0.8)
        axes[0, 0].set_title('AI Model Accuracy (%)', fontweight='bold')
        axes[0, 0].set_ylim([80, 100])
        axes[0, 0].grid(True, alpha=0.3, axis='y')
        
    elif company == 'betterment':
        # Betterment metrics
        quarters = ['Q1', 'Q2', 'Q3', 'Q4']
        aum = [150, 180, 210, 250]
        users = [45000, 52000, 61000, 75000]
        
        axes[0, 0].bar(quarters, aum, color='#10b981', alpha=0.8, label='AUM (M$)')
        axes[0, 0].set_title('Assets Under Management', fontweight='bold')
        axes[0, 0].legend()
        axes[0, 0].grid(True, alpha=0.3, axis='y')
        
    else:  # wealthfront
        # Wealthfront metrics
        strategies = ['Tax Loss\nHarvesting', 'Rebalancing', 'Diversification', 'Risk\nAdjustment']
        returns = [3.2, 2.8, 4.1, 3.5]
        
        axes[0, 0].barh(strategies, returns, color=['#06b6d4', '#10b981', '#f59e0b', '#7c3aed'], alpha=0.8)
        axes[0, 0].set_title('Strategy Returns (%)', fontweight='bold')
        axes[0, 0].grid(True, alpha=0.3, axis='x')
    
    # Growth chart for all
    years = ['2020', '2021', '2022', '2023', '2024']
    growth = [100, 145, 185, 240, 310]
    axes[0, 1].plot(years, growth, marker='D', linewidth=2.5, color='#10b981', markersize=8)
    axes[0, 1].fill_between(range(len(years)), growth, alpha=0.3, color='#10b981')
    axes[0, 1].set_title('Company Growth Index', fontweight='bold')
    axes[0, 1].grid(True, alpha=0.3)
    
    # Revenue breakdown
    revenue_sources = ['Subscriptions', 'APIs', 'Partnerships', 'Other']
    revenue_pct = [45, 30, 20, 5]
    colors = ['#2563eb', '#10b981', '#f59e0b', '#64748b']
    axes[1, 0].pie(revenue_pct, labels=revenue_sources, autopct='%1.1f%%', colors=colors, startangle=90)
    axes[1, 0].set_title('Revenue Distribution', fontweight='bold')
    
    # Customer satisfaction
    categories = ['Product', 'Support', 'Price', 'Reliability', 'Innovation']
    satisfaction = [4.6, 4.4, 4.2, 4.7, 4.5]
    axes[1, 1].bar(categories, satisfaction, color='#7c3aed', alpha=0.8)
    axes[1, 1].set_title('Customer Satisfaction Ratings', fontweight='bold')
    axes[1, 1].set_ylim([3.5, 5.0])
    axes[1, 1].grid(True, alpha=0.3, axis='y')
    
    plt.suptitle(f'{company.upper()} - Performance Analytics', fontsize=14, fontweight='bold', y=0.995)
    plt.tight_layout()
    
    img_base64 = fig_to_base64(fig)
    plt.close(fig)
    return jsonify({'image': img_base64})

# API endpoint for financial metrics
@app.route('/api/metrics')
def get_metrics():
    metrics = {
        'total_users': 125000,
        'transactions_today': 45678,
        'total_volume': 12500000,
        'active_portfolios': 8900,
        'avg_return': 12.5
    }
    return jsonify(metrics)

if __name__ == '__main__':
    print("=" * 60)
    print("🚀 Fintech Learning Platform - Python Backend")
    print("=" * 60)
    print("📊 Server running at: http://localhost:5000")
    print("🌐 Open your browser and navigate to: http://localhost:5000")
    print("=" * 60)
    print("\nAvailable API Endpoints:")
    print("  • /api/stock-chart - Stock price trends")
    print("  • /api/portfolio-chart - Portfolio allocation")
    print("  • /api/crypto-chart - Cryptocurrency analysis")
    print("  • /api/emi-breakdown - EMI breakdown visualization")
    print("  • /api/savings-growth - Savings growth projection")
    print("  • /api/metrics - Financial metrics")
    print("=" * 60)
    
    print("\n📊 Additional Chart Endpoints:")
    print("  • /api/risk-return-chart - Risk vs Return analysis")
    print("  • /api/market-sentiment-chart - Sector performance heatmap")
    print("  • /api/income-expense-chart - Income vs Expense breakdown")
    print("  • /api/crypto-price-chart - Cryptocurrency price history")
    print("  • /api/stock-data-chart - Stock market data comparison")
    print("  • /api/forex-chart - Exchange rates visualization")
    print("  • /api/payment-chart - Payment gateway analytics")
    print("  • /api/robo-advice-chart - Robo-advisor portfolios")
    print("  • /api/ethereum-chart - Ethereum network statistics")
    print("  • /api/block-chart - Blockchain block analysis")
    print("  • /api/case-study-chart/<company> - Case study analytics")
    print("=" * 60)
    
    app.run(debug=True, port=5000, host='0.0.0.0')




