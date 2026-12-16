import dotenv
from sentence_transformers import SentenceTransformer
dotenv.load_dotenv()
model=SentenceTransformer("all-MiniLM-L6-v2")
def main():
    sentences=[
        "There is a happy person",
        "there is a happy dog",
        "Today is sunday"
    ]
    embeddings=model.encode(sentences)
    print(embeddings.shape)
if __name__ == "__main__":
    main()