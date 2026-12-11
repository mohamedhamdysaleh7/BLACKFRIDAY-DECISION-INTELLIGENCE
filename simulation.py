import numpy as np
import pandas as pd

# تثبيت البذرة العشوائية عشان النتائج تكون ثابتة وقابلة للمقارنة
np.random.seed(42)

# 1. المدخلات الحقيقية المستخرجة من الداتا سيت (100,000 معاملة)
categories = {
    'Footwear':    {'mean_rev': 199.26, 'std_rev': 161.85, 'base_orders': 10104, 'unit_cost': 115.0, 'fixed_marketing': 450000},
    'Accessories': {'mean_rev': 271.23, 'std_rev': 232.98, 'base_orders': 10156, 'unit_cost': 155.0, 'fixed_marketing': 650000},
    'Beauty':      {'mean_rev': 137.70, 'std_rev': 118.56, 'base_orders': 9984,  'unit_cost': 78.0,  'fixed_marketing': 300000},
    'Sports':      {'mean_rev': 331.18, 'std_rev': 285.04, 'base_orders': 9975,  'unit_cost': 195.0, 'fixed_marketing': 850000}
}

# 2. إعدادات المحاكاة (1,000 سيناريو مستقبلي)
n_simulations = 1000
results = []

for cat, params in categories.items():
    # محاكاة متوسط الإيراد للطلب عبر 1000 سيناريو
    sim_rev_per_order = np.random.normal(params['mean_rev'], params['std_rev'] / np.sqrt(100), n_simulations)
    
    # محاكاة حجم الطلبات المتوقع (تذبذب بين 75% و 125% من الطلب التاريخي)
    sim_orders = np.random.uniform(0.75 * params['base_orders'], 1.25 * params['base_orders'], n_simulations)
    
    # حساب صافي الربح في كل سيناريو = (الإيراد - تكلفة الوحدة) * عدد الطلبات - تكلفة التسويق والمخزون الثابتة
    net_profit = (sim_rev_per_order - params['unit_cost']) * sim_orders - params['fixed_marketing']
    
    # استخراج مؤشرات القرار من المحاكاة
    expected_profit = np.mean(net_profit)
    profit_std = np.std(net_profit)
    worst_case_5pct = np.percentile(net_profit, 5) # أسوأ 5% من السيناريوهات (Value at Risk)
    prob_loss = np.mean(net_profit < 0) * 100       # احتمالية الخسارة %
    
    results.append({
        'Category (Alternative)': cat,
        'Expected Net Profit ($)': round(expected_profit, 2),
        'Profit Volatility ($)': round(profit_std, 2),
        'Worst Case 5% VaR ($)': round(worst_case_5pct, 2),
        'Probability of Loss (%)': round(prob_loss, 2)
    })

# عرض جدول نتائج المحاكاة
sim_df = pd.DataFrame(results).sort_values(by='Expected Net Profit ($)', ascending=False)
print("\n=== MONTE CARLO SIMULATION RESULTS (1,000 ITERATIONS) ===")
print(sim_df.to_string(index=False))