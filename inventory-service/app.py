from flask import Flask, jsonify

app = Flask(__name__)

# Sample inventory database
inventory = {
    "laptop": 10,
    "mobile": 15,
    "tablet": 5
}

# API to check product availability
@app.route('/inventory/<product>', methods=['GET'])
def check_inventory(product):

    if product not in inventory:
        return jsonify({
            "message": "Product not found"
        }), 404

    return jsonify({
        "product": product,
        "available_quantity": inventory[product],
        "status": "Available"
    }), 200

import os

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=int(os.environ.get("PORT", 5001)))
