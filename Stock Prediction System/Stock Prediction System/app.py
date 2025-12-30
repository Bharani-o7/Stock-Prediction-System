from flask import Flask, render_template, request
from model_utils import get_stock_prediction
from ai_insight import generate_insight  

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def home():
    price = None
    ticker = ""
    ai_analysis = "" 
    if request.method == 'POST':
        ticker = request.form['ticker'].upper().strip()
        price, current_price, recent_prices = get_stock_prediction(ticker)
        ai_analysis = generate_insight(current_price, price, recent_prices)  
    return render_template('index.html', price=price, ticker=ticker, ai_analysis=ai_analysis)  

if __name__ == '__main__':
    app.run(debug=True)