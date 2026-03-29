def generate_signals(data):
    data["Signal"] = 0

    # Buy when SMA20 crosses above SMA50
    data.loc[data["SMA20"] > data["SMA50"], "Signal"] = 1

    # Sell when SMA20 crosses below SMA50
    data.loc[data["SMA20"] < data["SMA50"], "Signal"] = -1

    return data