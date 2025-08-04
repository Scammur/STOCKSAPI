from flask import Flask, request, jsonify
import json
from os import system as sm
import os

app = Flask(__name__)
app.json.sort_keys = False
@app.route("/send-request", methods=['GET'])
def sendreq():
    try:
        if not os.path.exists("info.json"):
            with open("info.json", "w") as f:
                f.write("[]")

        item = request.args.get("item")
        barcode = request.args.get("sku")
        location = request.args.get("location")
        stocks = request.args.get("stock")
        stat = request.args.get("status")
        with open("info.json", "r") as file:
            data = json.load(file)

        # Append new data
        new_data = {
            "item": item,
            "barcode": barcode,
            "location": location,
            "stocks": stocks,
            "status": stat
        }
        data.append(new_data)

        with open("info.json", "w") as file:
            json.dump(data, file)

        return jsonify(data=new_data,status="REQUEST SUCCESS")

    except Exception as e:
        return jsonify(status="error", error=str(e)), 500

@app.route('/show-data', methods=['GET'])
def show_data():
    try:
        with open("info.json", "r") as file:
            data = json.load(file)
        return jsonify(data)
    except Exception as e:
        return jsonify({"error": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True)

