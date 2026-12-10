
import pandas as pd
import numpy as np

from pathlib import Path
from sentence_transformers import SentenceTransformer

# Project paths
BASE_DIR = Path(__file__).resolve().parents[1]

DATA_PATH = BASE_DIR / "data" / "processed" / "cleaned_tickets.csv"
OUTPUT_DIR = BASE_DIR / "data" / "processed"

OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# MiniLM embedding model
MODEL_NAME = "sentence-transformers/all-MiniLM-L6-v2"

def generate_embeddings():

    print("Loading cleaned dataset...")

    df = pd.read_csv(DATA_PATH)

    # Combine subject and description
    texts = (
        df["Ticket Subject"].fillna("").astype(str)
        + " "
        + df["Ticket Description"].fillna("").astype(str)
    ).tolist()

    print("Loading MiniLM model...")
    model = SentenceTransformer(MODEL_NAME)

    print("Generating embeddings...")

    embeddings = model.encode(
        texts,
        batch_size=32,
        show_progress_bar=True,
        normalize_embeddings=True
    )

    # Save embedding vectors
    embedding_path = OUTPUT_DIR / "ticket_embeddings.npy"
    np.save(embedding_path, embeddings)

    # Save corresponding ticket IDs separately
    metadata = pd.DataFrame({
        "Ticket ID": df["Ticket ID"],
        "embedding_index": range(len(df))
    })

    metadata.to_csv(
        OUTPUT_DIR / "embedding_metadata.csv",
        index=False
    )

    print("\nEmbedding generation completed!")
    print("Number of tickets:", len(embeddings))
    print("Embedding dimensions:", embeddings.shape[1])
    print("Saved embeddings to:", embedding_path)

if __name__ == "__main__":
    generate_embeddings()