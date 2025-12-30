import yfinance as yf
import numpy as np
import matplotlib
matplotlib.use('Agg') 
import matplotlib.pyplot as plt
from sklearn.preprocessing import MinMaxScaler
from keras.models import Sequential
from keras.layers import LSTM, Dense


def get_stock_prediction(ticker):
    try:
        print(f"[*] Predicting for {ticker}")
        data = yf.download(ticker, period="6mo", interval="1d", progress=False)

        if data.empty or len(data) < 90:
            print("[-] Not enough data for", ticker)
            return None, None, []

        close_prices = data["Close"].values.reshape(-1, 1)
        scaler = MinMaxScaler()
        scaled_data = scaler.fit_transform(close_prices)

        X, y = [], []
        for i in range(60, len(scaled_data)):
            X.append(scaled_data[i-60:i])
            y.append(scaled_data[i])
        X, y = np.array(X), np.array(y)

        model = Sequential()
        model.add(LSTM(50, return_sequences=True, input_shape=(60, 1)))
        model.add(LSTM(50))
        model.add(Dense(1))
        model.compile(optimizer='adam', loss='mean_squared_error')

        model.fit(X, y, epochs=2, batch_size=32, verbose=0)

        last_60 = scaled_data[-60:].reshape(1, 60, 1)
        prediction_scaled = model.predict(last_60, verbose=0)
        predicted_price = scaler.inverse_transform(prediction_scaled)[0][0]

        # Last 30 days for graph
        history = close_prices[-30:].flatten().tolist()
        forecast = history + [predicted_price]

        plot_prediction(history, predicted_price)
        print(f"[+] Predicted for {ticker}: ${predicted_price:.2f}")

        current_price = close_prices[-1][0]  # Latest actual price
        recent_prices = close_prices[-5:].flatten().tolist()  # Last 5 closing prices

        return round(predicted_price, 2), current_price, recent_prices

    except Exception as e:
        print(f"[ERROR] Failed to predict {ticker}: {e}")
        return None, None, []

def plot_prediction(history, predicted_price):
    future_day = len(history)
    plt.figure(figsize=(10, 5))
    plt.plot(range(len(history)), history, label="Last 30 Days", marker='o')
    plt.plot(future_day, predicted_price, 'ro', label="Predicted")
    plt.title("Stock Price Trend With 1-Day Forecast")
    plt.xlabel("Day")
    plt.ylabel("Price ($)")
    plt.legend()
    plt.grid(True)
    plt.tight_layout()
    plt.savefig("static/chart.png")
    plt.close()
