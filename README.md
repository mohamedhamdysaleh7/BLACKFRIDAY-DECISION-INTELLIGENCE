# BLACKFRIDAY — Decision Intelligence DSS

An interactive **Executive Decision Support System (DSS)** built to optimize Black Friday inventory and promotional budget allocation across retail product categories (**Footwear, Accessories, Beauty, and Sports**) using empirical sales data (`100,000` records).

---

## 🎯 Business Problem
Retail decision-makers must allocate limited Black Friday inventory and promotional budgets across competing product categories while accounting for demand volatility and revenue uncertainty.

## 🧠 Decision Methodologies
1. **Monte Carlo Simulation (`1,000` iterations, `seed = 42`):**
   - Models revenue per order using a Normal distribution ($\mu, \sigma / \sqrt{100}$) and demand fluctuations uniformly between `75%` and `125%` of baseline orders.
   - Evaluates Expected Net Profit, Profit Volatility (Std Dev), and Downside Loss Probability.
2. **Decision Analysis Under Uncertainty:**
   - Evaluates Payoff and Opportunity Loss (Regret) matrices across three market states: **High Demand (`1.25×`, 30%)**, **Moderate Demand (`1.00×`, 45%)**, and **Low Demand (`0.75×`, 25%)**.
   - Applies four decision rules: **EMV**, **Maximax**, **Maximin**, and **Minimax Regret**.
3. **Interactive Sensitivity Analysis:**
   - Real-time *What-If Extra Promo Discount* simulator (`0%–40%`) to test decision robustness and margin resilience.

---

## 📊 Key Findings & Recommendation
- **Recommended Alternative:** **Accessories**
- **Expected Net Profit (Monte Carlo):** `$525,884` (`2.7%` loss probability)
- **Expected Monetary Value (EMV):** `$545,187`
- **Minimax Regret:** `$22,455` (lowest maximum opportunity loss)




# 2. Run the interactive DSS dashboard
python dss_project_v.py
