from sklearn.linear_model import LinearRegression
import numpy as np

def predict_prices(data):
    data = data.dropna()

    # Use last 100 days
    data = data.tail(100)

    X = np.arange(len(data)).reshape(-1, 1)
    y = data["Close"].values

    model = LinearRegression()
    model.fit(X, y)

    # Predict next 10 days
    future_X = np.arange(len(data), len(data) + 10).reshape(-1, 1)
    predictions = model.predict(future_X)

    return predictions