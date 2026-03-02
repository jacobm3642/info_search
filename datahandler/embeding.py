from fastembed import TextEmbedding

model = TextEmbedding(model_name="BAAI/bge-small-en-v1.5")

def generate_embedding(documents):
    embedings = list(model.embed(documents))
    return zip(documents, embedings)


