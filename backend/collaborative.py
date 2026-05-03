import pandas as pd
import numpy as np
from sklearn.metrics.pairwise import cosine_similarity

def load_interactions():
    """Load user interaction data"""
    return pd.read_csv('data/user_interactions.csv')

def get_collaborative_recommendations(product_id, top_n=5):
    """
    Find products that similar users also liked
    (Collaborative Filtering)
    """
    df = load_interactions()
    
    # Create a user-product matrix
    # Rows = users, Columns = products, Values = ratings
    user_product_matrix = df.pivot_table(
        index='user_id',
        columns='product_id',
        values='rating'
    ).fillna(0)
    
    # Check if product exists in matrix
    if product_id not in user_product_matrix.columns:
        return []
    
    # Calculate similarity between products
    product_similarity = cosine_similarity(user_product_matrix.T)
    product_similarity_df = pd.DataFrame(
        product_similarity,
        index=user_product_matrix.columns,
        columns=user_product_matrix.columns
    )
    
    # Get similar products scores
    similar_scores = product_similarity_df[product_id].drop(product_id)
    
    # Return top N as a list
    top_products = similar_scores.sort_values(ascending=False).head(top_n)
    
    result = []
    for pid, score in top_products.items():
        result.append({
            'product_id': int(pid),
            'collaborative_score': round(float(score), 4)
        })
    
    return result