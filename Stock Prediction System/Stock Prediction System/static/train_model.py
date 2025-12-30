import yfinance as yf
import numpy as np
from sklearn.preprocessing import MinMaxScaler
from keras.models import Sequential
from keras.layers import LSTM, Dense

def train_and_save_model():
    data = yf.download("AAPL", period="6mo", interval="1d")['Close'].values.reshape(-1, 1)

    scaler = MinMaxScaler()
    scaled_data = scaler.fit_transform(data)

    x, y = [], []
    for i in range(60, len(scaled_data)):
        x.append(scaled_data[i-60:i])
        y.append(scaled_data[i])
    x, y = np.array(x), np.array(y)

    model = Sequential()
    model.add(LSTM(50, return_sequences=True, input_shape=(60, 1)))
    model.add(LSTM(50))
    model.add(Dense(1))
    model.compile(optimizer='adam', loss='mean_squared_error')
    model.fit(x, y, epochs=10, batch_size=32, verbose=1)

    model.save("lstm_model.h5")
    np.save("scaler_min.npy", scaler.data_min_)
    np.save("scaler_scale.npy", scaler.scale_)

if __name__ == "__main__":
    train_and_save_model()
