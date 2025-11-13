# Searchable-Q-A
AI Rag based project

# 🤖 AI Document Q&A with Gemini, ChromaDB, and Agno

This project is a Streamlit web application that allows you to "chat" with your PDF documents. It implements a Retrieval-Augmented Generation (RAG) pipeline using the `agno` library, Google's **Gemini** model, and the **ChromaDB** vector store.

The application automatically reads PDF files from a specified directory, embeds them using Gemini, stores them in a persistent vector database, and then uses a Gemini LLM to answer your questions based on the content of those documents.

## ✨ Features

* **Simple Web Interface:** Built with Streamlit for ease of use.
* **Automatic PDF Indexing:** On the first run, the app automatically finds, chunks, embeds, and stores the PDF documents.
* **Persistent Vector Storage:** Uses ChromaDB to save the document embeddings, so indexing only needs to be done once.
* **High-Quality Q&A:** Leverages the Google Gemini model (both for embeddings and for final answers) via the `agno` library.
* **Source Citing:** Displays the exact "context" chunks from the PDFs that were used to generate the answer.

## 📁 Project Structure

For the application to work, your files should be organized as follows:

## 🚀 How to Run This Project

Follow these steps to set up and run the application on your local machine.

### 1. Setup and Installation

1.  **Clone or Create Project:**
    * Create a new folder for your project.
    * Inside that folder, create a file named `app.py` and paste the provided Python script into it.

2.  **Create the Data Folder:**
    * In the same project folder, create a new directory named `data`.
    * Place your PDF files (`2506.02153.pdf`, `reasoning_models_paper.pdf`, etc.) inside this `data` folder.

3.  **Create a Virtual Environment (Recommended):**
    * It's a best practice to use a virtual environment to manage dependencies.
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows, use: venv\Scripts\activate
    ```

4.  **Create a `requirements.txt` file:**
    * Create a new file named `requirements.txt` in your project root.
    * Add the following libraries (which are imported or implied by your script):
    ```
    streamlit
    agno
    google-generativeai
    chromadb
    pdfplumber
    ```

5.  **Install Dependencies:**
    * Run the following command in your terminal:
    ```bash
    pip install -r requirements.txt
    ```

### 2. Configuration (Security)

1.  **Remove the Hardcoded API Key:**
    * Open your `app.py` file.
    * **DELETE** this line. It is very insecure.
    ```python
    # DELETE THIS LINE:
    os.environ["GOOGLE_API_KEY"] = "AIzaSyCiYvkfz8UtFDWrZXxeCZsZuIh8Hblfx5Q"
    ```

2.  **Set the API Key Securely:**
    * Instead, set the API key as an environment variable in your terminal *before* running the app.
    * **On macOS/Linux:**
        ```bash
        export GOOGLE_API_KEY="YOUR_ACTUAL_API_KEY_HERE"
        ```
    * **On Windows (Command Prompt):**
        ```bash
        set GOOGLE_API_KEY="YOUR_ACTUAL_API_KEY_HERE"
        ```
    * **On Windows (PowerShell):**
        ```bash
        $env:GOOGLE_API_KEY="YOUR_ACTUAL_API_KEY_HERE"
        ```

### 3. Run the Application

1.  **Start Streamlit:**
    * In your terminal (from the project root directory where `app.py` is), run:
    ```bash
    streamlit run app.py
    ```

2.  **Indexing (First Run Only):**
    * When you first open the app in your browser, it will check if the ChromaDB database is empty.
    * If it is, you will see a spinner: `📚 Indexing PDFs... This may take a minute...`
    * The app will read your PDFs from the `/data` folder, embed them, and save them. This may take a few moments.

3.  **Ask Questions!**
    * Once indexing is complete (or if it was already done), you can use the text box to ask questions about your documents.

## ⚙️ How It Works

This application is a RAG pipeline orchestrated by `agno`:

1.  **`setup_knowledge()`:** This function (cached by Streamlit) initializes the core components:
    * **Embedder:** `GeminiEmbedder` is chosen to create numerical representations (embeddings) of the text.
    * **Vector DB:** `ChromaDb` is set up to store these embeddings in a persistent way (in the `/tmp/chromadb` folder).
    * **Knowledge:** A `Knowledge` object is created, linking the embedder and the vector database.

2.  **Indexing:** The app checks if the ChromaDB collection is empty. If it is, it uses the `PDFReader` to load files from the `PDF_FILES` list, add them to the `Knowledge` object, which automatically handles chunking, embedding, and saving to the database.

3.  **Agent:** An `agno.Agent` is created using the `Gemini` model. This agent is linked to the `knowledge` base and is instructed to `search_knowledge=True`.

4.  **Query Process:** When you click "Ask":
    * The `agent.run(query)` method is called.
    * The `agno` agent first searches the `knowledge` base (ChromaDB) for text chunks relevant to your `query`.
    * It then passes your `query` *and* the relevant context chunks to the `Gemini` LLM.
    * The LLM generates an answer based *only* on the provided context.
    * The final response (answer) and the context it used are displayed in the Streamlit interface.

## 📦 Core Technologies

* **Application Framework:** [Streamlit](https://streamlit.io/)
* **RAG/Agent Framework:** [Agno](https://github.com/athina-ai/agno)
* **LLM & Embeddings:** [Google Gemini](https://ai.google.dev/)
* **Vector Database:** [ChromaDB](https://www.trychroma.com/)
* **PDF Parsing:** `PDFReader` (likely using `pdfplumber` or similar)
