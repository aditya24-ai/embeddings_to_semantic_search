# Embeddings to Semantic Search

A beginner-friendly Python project exploring how **text embeddings work** and how they can be used to build a basic **semantic search system** using Sentence Transformers and cosine similarity.

## Overview

Traditional keyword search looks for exact word matches, whereas semantic search focuses on understanding the meaning and context of a query.

In this project, I explore how text is converted into numerical vector representations (embeddings) and how these vectors can be compared to identify semantically similar sentences.

## Concepts Covered

- **Text Embeddings:** Converting text into numerical vector representations.
- **Sentence Transformers:** Generating sentence embeddings using a pre-trained model.
- **Vector Similarity:** Comparing embeddings using cosine similarity.
- **Semantic Search:** Finding the most relevant sentence based on meaning rather than exact keyword matches.

## How It Works

1. Take a collection of sentences as input.
2. Convert the sentences into embeddings using Sentence Transformers.
3. Convert the user's query into an embedding.
4. Calculate cosine similarity between the query embedding and each sentence embedding.
5. Identify and return the sentence with the highest similarity score.

## Technologies Used

- Python
- Sentence Transformers
- Cosine Similarity

## Installation

**1. Clone the repository**

```bash
git clone https://github.com/YOUR_USERNAME/embeddings_to_semantic_search.git
```

**2. Navigate to the project directory**

```bash
cd embeddings_to_semantic_search
```

**3. Install the dependencies**

```bash
pip install -r requirements.txt
```

## Usage

Run the Python script:

```bash
python main.py
```

Example input:

```python
sentences = [
    "There is a happy person",
    "There is a happy dog",
    "Today is sunday"
]

query = "There is a happy man"
```

The program compares the meaning of the query with the available sentences and returns the most semantically similar sentence.

## Learning Objectives

The main objective of this project is to understand the relationship between text embeddings and semantic search, and how numerical vector representations help computers identify similarities in the meaning of text.

## Future Improvements

- Implement similarity score ranking.
- Allow users to provide custom queries.
- Search through larger collections of text.
- Explore vector databases.
- Experiment with different embedding models.

---

**Learning AI/ML, one concept at a time.** 🚀
