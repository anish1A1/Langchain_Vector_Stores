from langchain_huggingface.embeddings import HuggingFaceEndpointEmbeddings
from langchain_community.vectorstores import Chroma

embedding = HuggingFaceEndpointEmbeddings(
    model_name = "Qwen/Qwen3-VL-Embedding-8B"
)
from langchain_core.documents import Document
