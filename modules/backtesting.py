def backtest(data):
    balance = 10000
    position = 0

    for i in range(len(data)):
        signal = int(data["Signal"].iloc[i])   # 👈 FIX
        price = float(data["Close"].iloc[i])   # 👈 FIX

        # Buy
        if signal == 1 and position == 0:
            position = balance / price
            balance = 0

        # Sell
        elif signal == -1 and position > 0:
            balance = position * price
            position = 0

    # Final value
    if position > 0:
        final_value = position * data["Close"].iloc[-1]
    else:
        final_value = balance

    return final_value