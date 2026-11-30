import numpy as np
def analyze_similarity(vector1, vector2):
    """
    Analyzes the similarity between two vectors using cosine similarity.

    Parameters:
    vector1 (np.ndarray): The first vector.
    vector2 (np.ndarray): The second vector.

    Returns:
    float: The cosine similarity between the two vectors.
    """
    # Ensure the vectors are numpy arrays
    vector1 = np.array(vector1)
    vector2 = np.array(vector2)

    # Calculate the dot product and magnitudes
    dot_product = np.dot(vector1, vector2)
    magnitude1 = np.linalg.norm(vector1)
    magnitude2 = np.linalg.norm(vector2)

    # Calculate cosine similarity
    if magnitude1 == 0 or magnitude2 == 0:
        return 0.0  # Avoid division by zero

    cosine_similarity = dot_product / (magnitude1 * magnitude2)
    
    return cosine_similarity
print(analyze_similarity([1, 2, 3], [4, 5, 6]))