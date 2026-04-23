from flask import Flask, jsonify
import os

app = Flask(__name__)

@app.route('/')
def root():
    return jsonify({"app": "dx-flask-test", "status": "ok"})

@app.route('/health')
def health():
    return jsonify({"healthy": True})

@app.route('/api/items')
def items():
    return jsonify({"items": [{"id": 1, "name": "Widget"}, {"id": 2, "name": "Gadget"}]})

@app.route('/api/items/<int:item_id>')
def item(item_id):
    return jsonify({"id": item_id, "name": f"Item {item_id}"})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
