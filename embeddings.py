import dotenv
from sentence_transformers import SentenceTransformer,util
from torch import embedding
from torch import embedding
dotenv.load_dotenv()
model=SentenceTransformer("all-MiniLM-L6-v2")

def find_closest(query,sentences):
    query_embedding=model.encode(query)
    sentences_embeddings=model.encode(sentences)

    closest_index=0
    closest_score=-1
    for index,vector in enumerate(sentences_embeddings):
        similarity=util.cos_sim(vector,query_embedding).item()
        if similarity>closest_score:
            closest_score=similarity
            closest_index=index
    return sentences[closest_index]

def main():
    sentences=[
        "There is a happy person",
        "There is a happy dog",
        "Today is sunday"
    ]
    query="There is a happy man"
    closest_sentence=find_closest(query,sentences)
    print(closest_sentence)
if __name__ == "__main__":
    main()