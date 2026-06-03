def detect_fraud(amount, transactions_today):
    if amount > 100000:
        return "High Risk Transaction"
    if transactions_today > 10:
        return "Suspicious Activity"
    return "Normal Transaction"

amount = float(input("Transaction Amount: "))
count = int(input("Transactions Today: "))
print(detect_fraud(amount, count))
