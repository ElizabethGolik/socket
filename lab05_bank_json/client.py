import socket
import json

sock = socket.socket()
sock.connect(('localhost', 9092))

action = input("Action (balance / deposit / withdraw): ").strip().lower()
request = {"action": action}
if action in ("deposit", "withdraw"):
    amount = int(input("Amount: ").strip())
    request["amount"] = amount

sock.send(json.dumps(request).encode())
data = sock.recv(1024).decode()
sock.close()

reply = json.loads(data)
if reply.get("ok"):
    print(f"Balance: {reply['balance']}")
else:
    print(f"Error: {reply.get('error', 'Unknown error')}")
