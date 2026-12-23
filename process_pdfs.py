import os
import json
from langchain_community.document_loaders import PyPDFLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter

# PDF folder
folder_path = "documents"

all_documents = []

# Read all PDF files
for filename in os.listdir(folder_path):

    if filename.endswith(".pdf"):

        file_path = os.path.join(folder_path, filename)

        loader = PyPDFLoader(file_path)
        documents = loader.load()

        all_documents.extend(documents)

        print("Loaded:", filename)

# Split text into chunks
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)

all_chunks = text_splitter.split_documents(all_documents)

# Save chunks
chunks_data = []

for chunk in all_chunks:
    chunks_data.append({
        "text": chunk.page_content,
        "source": chunk.metadata.get("source", ""),
        "page": chunk.metadata.get("page", 0)
    })

with open("chunks.json", "w", encoding="utf-8") as file:
    json.dump(chunks_data, file, ensure_ascii=False, indent=4)

print("\nPDF processing completed!")
print("Total PDF pages:", len(all_documents))
print("Total text chunks:", len(all_chunks))
print("Saved as chunks.json")

from langchain_google_genai import GoogleGenerativeAIEmbeddings
from dotenv import load_dotenv

# Load API key
load_dotenv()

# Create embedding model
embeddings_model = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001"
)

# Extract text from chunks
chunk_texts = [chunk["text"] for chunk in chunks_data]

# Generate embeddings
vectors = embeddings_model.embed_documents(chunk_texts)

print("\nEmbeddings generated successfully!")
print("Total embeddings:", len(vectors))
print("Vector dimensions:", len(vectors[0]))

import chromadb

# Create ChromaDB client
client = chromadb.PersistentClient(path="chroma_db")

# Create collection
collection = client.get_or_create_collection(
    name="placement_materials"
)

# Store embeddings
collection.upsert(
    ids=[f"chunk_{i}" for i in range(len(chunks_data))],
    documents=chunk_texts,
    embeddings=vectors,
    metadatas=[
        {
            "source": chunk["source"],
            "page": chunk["page"]
        }
        for chunk in chunks_data
    ]
)

print("\nEmbeddings stored in ChromaDB!")
print("Total stored:", collection.count())
