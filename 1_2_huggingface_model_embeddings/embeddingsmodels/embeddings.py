from langchain_huggingface import HuggingFaceEmbeddings

embeddings = HuggingFaceEmbeddings(
  model_name = "sentence-transformers/all-MiniLM-L6-v2"
)

vector = embeddings.embed_documents("Hello my School Name is Bhingar High School, Bhingar")

print(vector)