from sentence_transformers import SentenceTransformer
import numpy as np
import pandas as pd

# Load the AI model (downloads automatically first time)
model = SentenceTransformer('all-MiniLM-L6-v2')

def get_embeddings(products_df):
    """Convert product descriptions into vectors (embeddings)"""
    descriptions = products_df['description'].tolist()
    embeddings = model.encode(descriptions)
    return embeddings

def cosine_similarity_score(vec1, vec2):
    """Calculate how similar two products are (0 to 1)"""
    dot_product = np.dot(vec1, vec2)
    norm1 = np.linalg.norm(vec1)
    norm2 = np.linalg.norm(vec2)
    return dot_product / (norm1 * norm2)

def get_similar_products(product_id, products_df, top_n=5):
    """Find top N most similar products using embeddings"""
    embeddings = get_embeddings(products_df)
    
    # Find the index of the selected product
    idx = products_df[products_df['product_id'] == product_id].index[0]
    selected_embedding = embeddings[idx]
    
    scores = []
    for i, row in products_df.iterrows():
        if row['product_id'] != product_id:
            score = cosine_similarity_score(selected_embedding, embeddings[i])
            scores.append({
                'product_id': row['product_id'],
                'name': row['name'],
                'category': row['category'],
                'price': row['price'],
                'similarity_score': round(float(score), 4)
            })
    
    # Sort by similarity score (highest first)
    scores.sort(key=lambda x: x['similarity_score'], reverse=True)
    return scores[:top_n]