# Course Review Classification Project

A machine learning project that classifies student course reviews as "Good" or "Bad" using BERT embeddings and sklearn classifiers.

## Project Overview

This project demonstrates a complete NLP classification pipeline:
- Loads course review data from JSON
- Preprocesses text (lowercase, remove punctuation, remove stopwords)
- Generates BERT embeddings for text classification
- Trains and compares three classifiers: KNN, SVM, and RandomForest
- Evaluates models using comprehensive metrics

## Results

**Best Model: SVM** (F1-Score: 0.7381)

| Model | Accuracy | Precision | Recall | F1-Score |
|-------|----------|-----------|--------|----------|
| SVM | 76.03% | 75.78% | 76.03% | 73.81% |
| RandomForest | 72.76% | 72.34% | 72.76% | 68.92% |
| KNN | 70.53% | 68.67% | 70.53% | 68.36% |

See detailed analysis in `notebooks/train_playground.ipynb`.

## Project Structure

```
W5-classifier/
├── data/
│   ├── raw/
│   │   └── course_data.json          # Raw course review data (14,838 reviews)
│   └── processed/
│       ├── reviews_dataset.csv       # Cleaned and preprocessed dataset
│       └── embeddings.npy            # BERT embeddings (768-dim vectors)
├── src/
│   ├── __init__.py
│   ├── config.py                     # Configuration (paths, hyperparameters)
│   ├── utils.py                      # Text preprocessing utilities
│   └── embeddings.py                 # BERT embeddings extraction
├── notebooks/
│   ├── data_loading.ipynb            # Data preprocessing pipeline
│   └── train_playground.ipynb        # Model training and evaluation
├── pyproject.toml                    # Dependencies (uv)
├── uv.lock                           # Locked dependencies
└── README.md                         # This file
```

## Setup

This project uses `uv` for dependency management.

1. **Install dependencies:**
```bash
uv sync
```

2. **Activate the virtual environment:**
```bash
source .venv/bin/activate  # On macOS/Linux
# or
.venv\Scripts\activate     # On Windows
```

## Usage

### 1. Data Preprocessing (`notebooks/data_loading.ipynb`)

This notebook handles:
- Loading raw JSON data (8,479 courses → 14,838 reviews)
- Filling missing course_ratings using useful/liked percentages
- Text preprocessing (lowercase, remove punctuation/stopwords)
- Removing duplicates
- Saving cleaned dataset

**Output:** `data/processed/reviews_dataset.csv`

### 2. Model Training (`notebooks/train_playground.ipynb`)

This notebook:
- Loads preprocessed dataset
- Generates BERT embeddings (saves to avoid recomputation)
- Splits data (80/20 train/test)
- Trains three classifiers:
  - **KNN** (K-Nearest Neighbors)
  - **SVM** (Support Vector Machine with RBF kernel)
  - **RandomForest** (100 trees)
- Evaluates with confusion matrix, accuracy, precision, recall, F1-score
- Compares and visualizes results

**Output:** 
- `data/processed/embeddings.npy` (BERT embeddings)
- Performance comparison charts and metrics

## Key Features

- **Centralized Configuration**: All paths and settings in `src/config.py`
- **BERT Embeddings**: Pre-trained BERT-base-uncased (768 dimensions)
- **Comprehensive Evaluation**: Confusion matrices, accuracy, precision, recall, F1-score
- **Visual Comparisons**: Side-by-side confusion matrices and metric comparisons
- **Efficient**: Embeddings cached to avoid recomputation

## Dependencies

- **transformers** - BERT tokenizer and model
- **torch** - PyTorch backend
- **scikit-learn** - Classifiers (KNN, SVM, RandomForest)
- **pandas** - Data manipulation
- **numpy** - Numerical operations
- **matplotlib/seaborn** - Visualization
- **nltk** - Text preprocessing (stopwords)
- **tqdm** - Progress bars
- **ipykernel** - Jupyter notebook support

## Workflow Summary

1. **Load Data**: Extract reviews from JSON (one row per review)
2. **Preprocess**: Clean text, fill missing ratings, remove duplicates
3. **Embeddings**: Generate BERT embeddings (once, saved for reuse)
4. **Train**: Train KNN, SVM, and RandomForest on embeddings
5. **Evaluate**: Compare performance using multiple metrics
6. **Analyze**: Understand why SVM performed best (see notebook analysis)

## Why SVM Performed Best?

SVM outperformed KNN and RandomForest because:
- **High-dimensional embeddings** (768-dim): SVM's RBF kernel excels in high-dimensional spaces
- **Non-linear boundaries**: RBF kernel captures complex semantic relationships
- **Margin maximization**: Better generalization through optimal decision boundaries
- **Curse of dimensionality**: KNN struggles with distance metrics in high dimensions
- **Dense features**: RandomForest's axis-aligned splits are less effective on dense embeddings

See comprehensive analysis in the training notebook.

## Files Description

- **`src/config.py`**: Centralized paths and configuration
- **`src/utils.py`**: Text preprocessing functions
- **`src/embeddings.py`**: BERT embedding extraction class
- **`data/raw/course_data.json`**: Raw input data
- **`data/processed/reviews_dataset.csv`**: Cleaned dataset for training
- **`data/processed/embeddings.npy`**: Pre-computed BERT embeddings

## Notes

- BERT embedding generation takes ~20-40 minutes on CPU (14k reviews)
- Embeddings are saved to avoid recomputation on subsequent runs
- All paths are absolute and managed through `config.py`
- The project uses stratified train/test split for balanced classes
