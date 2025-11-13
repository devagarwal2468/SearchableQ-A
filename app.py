import os
import time
import streamlit as st
from agno.agent import Agent
from agno.models.google import Gemini
from agno.knowledge.reader.pdf_reader import PDFReader
from agno.knowledge.knowledge import Knowledge
from agno.vectordb.chroma import ChromaDb
from agno.knowledge.embedder.google import GeminiEmbedder

import os
os.environ["GOOGLE_API_KEY"] = "ENTER_YOUR_GEMINI_API_HERE"


# -----------------------------
# CONFIGURATION
# -----------------------------
st.set_page_config(page_title="AI Document Q&A", page_icon="🤖", layout="wide")

PDF_FILES = [
    "data/2506.02153.pdf",
    "data/reasoning_models_paper.pdf",
]

VECTOR_PATH = "tmp/chromadb"
COLLECTION_NAME = "ai_docs"

# -----------------------------
# 1️⃣ INITIALIZE KNOWLEDGE BASE
# -----------------------------
@st.cache_resource
def setup_knowledge():
    embedder = GeminiEmbedder()
    vector_db = ChromaDb(
        collection=COLLECTION_NAME,
        path=VECTOR_PATH,
        persistent_client=True,
        embedder=embedder,  # ✅ explicitly set Gemini embedder
    )

    knowledge = Knowledge(
        name="Research Papers Knowledge Base",
        description="Contains embedded chunks from Gemini and Anthropic reasoning papers.",
        vector_db=vector_db,
    )

    # ✅ Check if collection is empty
    try:
        chroma_client = vector_db.client
        collection = chroma_client.get_or_create_collection(COLLECTION_NAME)
        existing_count = collection.count()
    except Exception:
        existing_count = 0

    if existing_count == 0:
        with st.spinner("📚 Indexing PDFs... This may take a minute..."):
            for pdf_path in PDF_FILES:
                if os.path.exists(pdf_path):
                    knowledge.add_content(path=pdf_path, reader=PDFReader())
            st.success("✅ PDFs added and embedded!")

    return knowledge




knowledge = setup_knowledge()

# -----------------------------
# 2️⃣ CREATE AGENT WITH GEMINI MODEL
# -----------------------------
agent = Agent(
    model=Gemini(id="gemini-2.0-flash-001"),
    knowledge=knowledge,
    search_knowledge=True,
)

# -----------------------------
# 3️⃣ STREAMLIT INTERFACE
# -----------------------------
st.title("🔍 AI Document Q&A with Gemini + ChromaDB")
st.caption("Ask questions from the provided research papers and get AI-powered answers.")

query = st.text_input("Enter your question:", placeholder="e.g., What are reasoning models?")

if st.button("Ask"):
    if not query.strip():
        st.warning("Please enter a valid question.")
    else:
        start_time = time.time()
        with st.spinner("Thinking..."):
            response = agent.run(query)
        end_time = time.time()

        # ✅ Display answer
        st.subheader("🧠 Answer")
        st.markdown(getattr(response, "output_text", getattr(response, "content", "")))

        # ✅ Display sources / context (if available)
        if hasattr(response, "context") and response.context:
            st.subheader("📄 Context Used")
            for i, ctx in enumerate(response.context):
                text = ctx.get("text", "")
                st.markdown(f"**Chunk {i+1}:**\n\n{text[:500]}...")

        # ✅ Query response time
        st.caption(f"⏱ Response Time: {end_time - start_time:.2f} seconds")


st.divider()
st.markdown("**Powered by Agno + Gemini + ChromaDB** 🚀")
