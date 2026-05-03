import pandas as pd
from embeddings import get_similar_products
from collaborative import get_collaborative_recommendations

def get_hybrid_recommendations(product_id, top_n=5):
    """
    Combine cosine similarity + collaborative filtering
    into one final ranked list
    """
    products_df = pd.read_csv('data/products.csv')

    # Get scores from both ML methods
    similar_products = get_similar_products(product_id, products_df, top_n=10)
    collaborative = get_collaborative_recommendations(product_id, top_n=10)

    # Convert collaborative to a dictionary for easy lookup
    collab_dict = {
        item['product_id']: item['collaborative_score']
        for item in collaborative
    }

    # Combine both scores (hybrid ranking)
    ranked = []
    for item in similar_products:
        pid = item['product_id']

        similarity_score = item['similarity_score']
        collaborative_score = collab_dict.get(pid, 0.0)

        # Final score = 60% similarity + 40% collaborative
        final_score = round(
            (0.6 * similarity_score) + (0.4 * collaborative_score), 4
        )

        ranked.append({
            'product_id': pid,
            'name': item['name'],
            'category': item['category'],
            'price': item['price'],
            'similarity_score': similarity_score,
            'collaborative_score': collaborative_score,
            'final_score': final_score
        })

    # Sort by final score
    ranked.sort(key=lambda x: x['final_score'], reverse=True)
    return ranked[:top_n]