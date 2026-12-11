import numpy as np
import pandas as pd


categories = {
    'Footwear':    {'mean_rev': 199.26, 'std_rev': 161.85, 'base_orders': 10104, 'unit_cost': 115.0, 'fixed_marketing': 450000},
    'Accessories': {'mean_rev': 271.23, 'std_rev': 232.98, 'base_orders': 10156, 'unit_cost': 155.0, 'fixed_marketing': 650000},
    'Beauty':      {'mean_rev': 137.70, 'std_rev': 118.56, 'base_orders': 9984,  'unit_cost': 78.0,  'fixed_marketing': 300000},
    'Sports':      {'mean_rev': 331.18, 'std_rev': 285.04, 'base_orders': 9975,  'unit_cost': 195.0, 'fixed_marketing': 850000}
}

# ==========================================================
#  Decision Analysis (Payoff Table & Criteria)
# ==========================================================

states = {'High Demand (125%)': 1.25, 'Moderate Demand (100%)': 1.00, 'Low Demand (75%)': 0.75}
probs = [0.30, 0.45, 0.25]  # احتمالات السوق

payoff_data = {}
for cat, p in categories.items():
    margin_per_unit = p['mean_rev'] - p['unit_cost']
    payoff_data[cat] = [
        round(margin_per_unit * (p['base_orders'] * mult) - p['fixed_marketing'], 2)
        for mult in states.values()
    ]

payoff_df = pd.DataFrame(payoff_data, index=states.keys()).T
print("=== 1. PAYOFF TABLE ($) ===")
print(payoff_df)

# حساب المعايير الأربعة (Maximax, Maximin, Minimax Regret, EMV)
summary_da = pd.DataFrame(index=payoff_df.index)
summary_da['Maximax (Optimistic)'] = payoff_df.max(axis=1)
summary_da['Maximin (Conservative)'] = payoff_df.min(axis=1)

# (Regret Table)
regret_df = payoff_df.max(axis=0) - payoff_df
summary_da['Max Regret'] = regret_df.max(axis=1)
summary_da['EMV ($)'] = (payoff_df * probs).sum(axis=1).round(2)

print("\n=== 2. DECISION ANALYSIS CRITERIA SUMMARY ===")
print(summary_da)
print(f"\n-> Best under Maximax: {summary_da['Maximax (Optimistic)'].idxmax()}")
print(f"-> Best under Maximin: {summary_da['Maximin (Conservative)'].idxmax()}")
print(f"-> Best under Minimax Regret: {summary_da['Max Regret'].idxmin()}")
print(f"-> Best under EMV: {summary_da['EMV ($)'].idxmax()}")

# ==========================================================
#  عينة الحساب اليدوي للـ Monte Carlo (first 5 trials Accessories)
# ==========================================================
np.random.seed(42)
acc = categories['Accessories']
rev_5 = np.random.normal(acc['mean_rev'], acc['std_rev'] / np.sqrt(100), 5)
ord_5 = np.random.uniform(0.75 * acc['base_orders'], 1.25 * acc['base_orders'], 5)
prof_5 = (rev_5 - acc['unit_cost']) * ord_5 - acc['fixed_marketing']

manual_sample = pd.DataFrame({
    'Iteration': [1, 2, 3, 4, 5],
    'Simulated Rev/Order ($)': rev_5.round(2),
    'Simulated Orders': ord_5.round(0).astype(int),
    'Calculated Net Profit ($)': prof_5.round(2)
})
print("\n=== 3. MANUAL VERIFICATION SAMPLE (5 ITERATIONS - ACCESSORIES) ===")
print(manual_sample.to_string(index=False))