from flask import Flask, request

app = Flask(__name__)

@app.route('/webhook', methods=['POST'])
def webhook():
    data = request.json
    print("Received alert:", data)


    if data.get("action") == "buy":
        print("✅ Execute BUY order for", data.get("symbol"))
    elif data.get("action") == "sell":
        print("Execute SELL order for", data.get("symbol"))

    return {"status": "ok"}

if __name__ == '__main__':
    app.run()