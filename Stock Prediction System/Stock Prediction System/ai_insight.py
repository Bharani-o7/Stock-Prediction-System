import numpy as np

def generate_insight(current_price, predicted_price, recent_closing_prices):
    change_percent = ((predicted_price - current_price) / current_price) * 100
    trend = "upward" if predicted_price > current_price else "downward"
    avg_recent = np.mean(recent_closing_prices[-5:])  # 5-day average

    # Determine trend strength
    if abs(change_percent) > 5:
        trend_strength = "strong"
    elif abs(change_percent) > 2:
        trend_strength = "moderate"
    else:
        trend_strength = "weak"

    # Recommendation logic
    if change_percent > 2:
        recommendation = "Buy"
        reason = "Predicted price increase indicates potential profit."
    elif change_percent < -2:
        recommendation = "Avoid"
        reason = "Predicted decline suggests risk of loss."
    else:
        recommendation = "Hold"
        reason = "Minor fluctuation predicted, consider holding."

    # Insight message
    insight = f"""
📊 AI Insight:
The stock shows a {trend_strength} {trend} trend with a predicted change of {change_percent:.2f}%.
Recommendation: {recommendation}

Key Factors:
- Current Price: ${current_price:.2f}
- Predicted Price: ${predicted_price:.2f}
- 5-day Average Price: ${avg_recent:.2f}
- Reason: {reason}
"""
    return insight.strip()
