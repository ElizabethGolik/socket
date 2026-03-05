import socket
import json

class Bank:
    def __init__(self):
        self.balance = 0

    def balance(self):
        return self.balance

    def deposit(self, amount):
        self.balance += amount
        return True

    def withdraw(self, amount):
        if amount <= self.balance:
            self.balance -= amount
            return True
        return False

# Создаём сокет
sock = socket.socket()
sock.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)  # для удобства перезапуска
sock.bind(('', 9092))
sock.listen(5)
print("Bank server listening on port 9092")

bank = Bank()

while True:
    conn, addr = sock.accept()
    print(f"New client: {addr}")
    data = conn.recv(1024).decode()
    if not data:
        conn.close()
        continue

    try:
        request = json.loads(data)
        action = request.get("action")
        amount = request.get("amount", 0)

        response = {"ok": False, "balance": bank.balance()}

        if action == "balance":
            response["ok"] = True
        elif action == "deposit":
            bank.deposit(amount)
            response["ok"] = True
        elif action == "withdraw":
            if bank.withdraw(amount):
                response["ok"] = True
            else:
                response["error"] = "Insufficient funds"
        else:
            response["error"] = "Unknown action"

        response["balance"] = bank.balance()
        conn.send(json.dumps(response).encode())

    except Exception as e:
        error_response = {"ok": False, "error": str(e)}
        conn.send(json.dumps(error_response).encode())

    conn.close()
