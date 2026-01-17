import os

# Get project root directory (parent of src/)
PROJECT_ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Data paths (relative to project root)
RAW_DATA_PATH = os.path.join(PROJECT_ROOT, "data/raw/course_data.json")
PROCESSED_DATA_PATH = os.path.join(PROJECT_ROOT, "data/processed/reviews_dataset.csv")
EMBEDDINGS_PATH = os.path.join(PROJECT_ROOT, "data/processed/embeddings.npy")

# Model configuration
BERT_MODEL_NAME = "bert-base-uncased"

# Training parameters
TEST_SIZE = 0.2
RANDOM_STATE = 42
