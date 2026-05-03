import { useState, useEffect } from 'react';
import axios from 'axios';
import './App.css';

function App() {
  const [products, setProducts] = useState([]);
  const [selectedProduct, setSelectedProduct] = useState(null);
  const [recommendations, setRecommendations] = useState([]);
  const [loading, setLoading] = useState(false);

  // Fetch all products when app loads
  useEffect(() => {
    axios.get('http://127.0.0.1:5000/products')
      .then(res => setProducts(res.data))
      .catch(err => console.error(err));
  }, []);

  // Fetch recommendations when a product is clicked
  const handleProductClick = (product) => {
    setSelectedProduct(product);
    setLoading(true);
    setRecommendations([]);

    axios.get(`http://127.0.0.1:5000/recommend/${product.product_id}`)
      .then(res => {
        setRecommendations(res.data.recommendations);
        setLoading(false);
      })
      .catch(err => {
        console.error(err);
        setLoading(false);
      });
  };

  return (
    <div className="app">
      <h1>🛍️ AI Product Recommender</h1>
      <p className="subtitle">
        Click any product to see AI-powered recommendations using
        Embeddings + Collaborative Filtering
      </p>

      {/* Products Grid */}
      <div className="products-grid">
        {products.map(product => (
          <div
            key={product.product_id}
            className={`product-card ${selectedProduct?.product_id === product.product_id ? 'selected' : ''}`}
            onClick={() => handleProductClick(product)}
          >
            <span className="category">{product.category}</span>
            <h3>{product.name}</h3>
            <p className="price">₹{product.price}</p>
          </div>
        ))}
      </div>

      {/* Recommendations Section */}
      {selectedProduct && (
        <div className="recommendations">
          <h2>
            Recommendations for "{selectedProduct.name}"
          </h2>

          {loading && (
            <p className="loading">🤖 AI is thinking...</p>
          )}

          {recommendations.map((rec, index) => (
            <div key={rec.product_id} className="rec-card">
              <div className="rec-info">
                <h4>#{index + 1} {rec.name}</h4>
                <p>{rec.category} • ₹{rec.price}</p>
              </div>

              <div className="scores">
                {/* Similarity Score Bar */}
                <div className="score-bar">
                  <p className="score-label">
                    Similarity: {(rec.similarity_score * 100).toFixed(0)}%
                  </p>
                  <div className="bar-track">
                    <div
                      className="bar-fill similarity"
                      style={{ width: `${rec.similarity_score * 100}%` }}
                    />
                  </div>
                </div>

                {/* Collaborative Score Bar */}
                <div className="score-bar">
                  <p className="score-label">
                    Collaborative: {(rec.collaborative_score * 100).toFixed(0)}%
                  </p>
                  <div className="bar-track">
                    <div
                      className="bar-fill collaborative"
                      style={{ width: `${rec.collaborative_score * 100}%` }}
                    />
                  </div>
                </div>

                {/* Final Score Bar */}
                <div className="score-bar">
                  <p className="score-label">
                    Final Score: {(rec.final_score * 100).toFixed(0)}%
                  </p>
                  <div className="bar-track">
                    <div
                      className="bar-fill final"
                      style={{ width: `${rec.final_score * 100}%` }}
                    />
                  </div>
                </div>
              </div>
            </div>
          ))}

          {!loading && recommendations.length === 0 && (
            <p className="hint">No recommendations found.</p>
          )}
        </div>
      )}

      {!selectedProduct && (
        <p className="hint">👆 Click any product above to see AI recommendations!</p>
      )}
    </div>
  );
}

export default App;