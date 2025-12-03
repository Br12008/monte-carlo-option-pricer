Monte Carlo Option Pricing & Mispricing Dashboard

A quantitative finance project built in Python, featuring full simulation, option mispricing detection, and multi-visual analytics.

🔍 Overview

This project implements a full-stack Monte Carlo option pricing engine that:

Simulates Geometric Brownian Motion (GBM) price paths

Prices European call options via Monte Carlo

Computes Black–Scholes benchmark values

Pulls real options chain data from Yahoo Finance

Detects mispriced options by comparing fair value vs. market

Generates a complete analytics dashboard with multiple visualisations

Produces a simulation summary like professional quant workflows

Everything runs through a simple function:

run_option_dashboard("PLTR")


Or for any stock:

run_option_dashboard("AAPL")
run_option_dashboard("NVDA")
run_option_dashboard("MSFT")

🧠 Features
✔ 1. Geometric Brownian Motion (GBM)

Simulates thousands of future price paths using:

Drift (μ) estimated from recent returns

Volatility (σ) computed via historical variance

Risk-free rate

Time horizon (default: 1 year)

✔ 2. Monte Carlo Pricing

Computes:

Discounted call payoffs

Mean simulated option value

Convergence to the Black–Scholes price

Sensitivity to number of paths

✔ 3. Real Options Chain + Mispricing Scanner

For the selected ticker:

Loads next available option expiries

Pulls all call options

Computes Monte Carlo fair value for each strike

Compares to real market prices

Flags options that are undervalued / overvalued

✔ 4. Visual Analytics Dashboard

Automatically generates plots:

📈 GBM simulated price paths

🔵 Discounted payoff distribution

📉 Convergence curve vs. Black–Scholes

📊 Mispricing distribution

📋 Table of all option strikes + mispricing values

🏁 Payoff function at expiry

📊 Example Outputs
1. GBM Paths

Simulated forward price paths under risk-neutral drift.

📁 Project Structure
monte-carlo-option-pricer/
│
├── mc_pricer.py               # Monte Carlo pricing engine
├── black_scholes.py           # Black-Scholes analytic formula
├── pltr_option_finder.py      # Option chain data loader + mispricing scanner
├── example_notebook.ipynb     # Dashboard notebook
│
├── utils/                     # Storage for images + helper files
│   ├── gbm.png
│   ├── discount.png
│   ├── convergence.png
│   ├── call_payoff.png
│   ├── mispricing.png
│   └── ...
│
├── results/                   # (Optional) CSV/JSON outputs
│
└── README.md                  # You are here

🧪 Run the Dashboard

Install dependencies:

pip install numpy pandas matplotlib yfinance scipy


Then run:

from example_notebook import run_option_dashboard

run_option_dashboard("PLTR")


Or any other ticker:

run_option_dashboard("NVDA")
run_option_dashboard("AAPL")
run_option_dashboard("TSLA")

📘 Simulation Summary Example
== Simulation summary ==
mean_final      : 174.20
median_final    : 146.16
p5              : 64.54
p95             : 432.16
min             : 57.21
max             : 548.13

Probability final price > current price: 26.0%
Probability final price < 80% of current: 40.0%

📈 Option Mispricing Table (Example)
Expiry	Strike	Market Price	MC Fair Value	Diff
2025-01-17	95	58.30	78.72	+20.42
2025-01-17	100	52.59	70.14	+17.55
2025-01-17	110	41.17	58.07	+16.89
...	...	...	...	...

Positive Diff → Option appears underpriced
Negative Diff → Option appears overpriced

🛠 Technologies Used

Python 3.10+

NumPy / Pandas – vectorised simulation

Matplotlib – visualisation

yFinance – live market data

SciPy – Black–Scholes implementation

🧑‍💻 Author

Benjamin R.
Student in the International Baccalaureate (IBDP)
Aspiring quantitative finance & data-driven investing student

⭐ If you found this useful…

A star ⭐ on the repo would be greatly appreciated!
