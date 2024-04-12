# /// script
# requires-python = ">=3.10"
# dependencies = [
#     "openai",
#     "scikit-learn",
# ]
# ///

import os
from openai import OpenAI
from sklearn.cluster import KMeans
from collections import Counter

def main():
    # 1. Read the product descriptions, stripping blank lines
    file_path = "q-embeddings-clustering.txt"
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            descriptions = [line.strip() for line in f if line.strip()]
    except FileNotFoundError:
        print(f"Error: Could not find {file_path}. Make sure it is in the same directory.")
        return

    if len(descriptions) != 50:
        print(f"Warning: Found {len(descriptions)} valid lines. The assignment expects exactly 50.")

    # 2. Generate embeddings using OpenAI in a single batched call
    # Note: Requires OPENAI_API_KEY environment variable to be set.
    client = OpenAI()
    
    response = client.embeddings.create(
        input=descriptions,
        model="text-embedding-3-small"
    )
    
    # Extract the vector data from the response
    embeddings = [item.embedding for item in response.data]

    # 3. Perform K-Means clustering strictly as required
    kmeans = KMeans(n_clusters=5, random_state=42, n_init=10)
    kmeans.fit(embeddings)

    # 4. Find the cluster with the most items
    labels = kmeans.labels_
    label_counts = Counter(labels)
    
    # most_common(1) returns a list like [(cluster_id, count)]
    largest_cluster_label, largest_cluster_count = label_counts.most_common(1)[0]

    # 5. Output exactly in the required submission format
    print(f"{largest_cluster_label}, {largest_cluster_count}")

if __name__ == "__main__":
    main()