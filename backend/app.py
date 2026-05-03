from flask import Flask, jsonify, request
from flask_cors import CORS
import pandas as pd
from ranker import get_hybrid_recommendations

app = Flask(__name__)
CORS(app)  # Allows React frontend to talk to this backend

# ─── Route 1: Get all products ───────────────────────────
@app.route('/products', methods=['GET'])
def get_products():
    products_df = pd.read_csv('data/products.csv')
    return jsonify(products_df.to_dict(orient='records'))

# ─── Route 2: Get recommendations for a product ──────────
@app.route('/recommend/<int:product_id>', methods=['GET'])
def recommend(product_id):
    try:
        results = get_hybrid_recommendations(product_id, top_n=5)
        return jsonify({
            'product_id': product_id,
            'recommendations': results
        })
    except Exception as e:
        return jsonify({'error': str(e)}), 400

# ─── Route 3: Health check ───────────────────────────────
@app.route('/', methods=['GET'])
def home():
    return jsonify({'status': 'AI Recommendation Backend is running!'})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
