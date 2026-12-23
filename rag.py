import os
import chromadb
from dotenv import load_dotenv
from langchain_google_genai import (
    GoogleGenerativeAIEmbeddings,
    ChatGoogleGenerativeAI
)

load_dotenv()

# Gemini Embeddings
embeddings_model = GoogleGenerativeAIEmbeddings(
    model="models/gemini-embedding-001"
)

# Connect ChromaDB
client = chromadb.PersistentClient(path="chroma_db")

collection = client.get_collection(
    name="placement_materials"
)

# Gemini Chat Model
llm = ChatGoogleGenerativeAI(
    model="gemini-3.5-flash-lite"
)



def ask_question(question):

    question = question.strip()

    if not question:
        return "Please enter a question! 😊"

    greetings = ["hi", "hii", "hello", "hey"]

    if question.lower() in greetings:
        return "Hello! 👋 Welcome to AI Placement Preparation Assistant. How can I help you today?"

    query_vector = embeddings_model.embed_query(question)

    results = collection.query(
        query_embeddings=[query_vector],
        n_results=3
    )

    context = "\n\n".join(results["documents"][0])

    prompt = f"""\
You are a helpful AI assistant for placement preparation.

First, understand the student's question. Answer only questions related to Python, Java, SQL, aptitude, HR interviews, or placement preparation.

If the question is unrelated to these topics, politely say:
"Sorry, I can only help with Python, Java, SQL, aptitude, HR interviews, and placement preparation questions."

For placement-related questions, use the uploaded study materials as the primary source. If the answer is not available in the materials, use your general knowledge.

Give clear, accurate, student-friendly answers. Use examples wherever helpful.

Uploaded Study Material:
{context}

Student Question:
{question}
"""

    response = llm.invoke(prompt)

    return response.content
