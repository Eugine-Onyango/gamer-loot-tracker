from flask import Flask, jsonify

# We are building the toy!
app = Flask(__name__)

# This tells the toy what to do when someone visits the main page
@app.route('/')
def home():
    return jsonify({
        "status": "success",
        "message": "Welcome to the Gamer Loot Tracker!",
        "inventory": [
            "Shadow Katana", 
            "Smoke Bombs", 
            "Stolen Sports Car", 
            "Heist Money"
        ]
    })

# This turns the toy on and sets it to channel 5000
if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)