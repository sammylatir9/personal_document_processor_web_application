# ==========================================
# IMPORT REQUIRED LIBRARIES
# ==========================================

from langchain_community.document_loaders import PyPDFLoader

from langchain_text_splitters import RecursiveCharacterTextSplitter

from langchain_community.vectorstores import FAISS

from langchain_huggingface import HuggingFaceEmbeddings

# Import LLM function
from worker import get_llm_response


# ==========================================
# GLOBAL VECTOR DATABASE
# ==========================================

vector_db = None


# ==========================================
# PDF PROCESSING FUNCTION
# ==========================================

def process_pdf(pdf_path):

    global vector_db

    print("Loading PDF...")


    # --------------------------------------
    # LOAD PDF DOCUMENT
    # --------------------------------------

    loader = PyPDFLoader(pdf_path)

    documents = loader.load()

    print(f"Loaded {len(documents)} pages")


    # --------------------------------------
    # SPLIT DOCUMENT INTO CHUNKS
    # --------------------------------------

    text_splitter = RecursiveCharacterTextSplitter(

        chunk_size=1000,

        chunk_overlap=200
    )

    chunks = text_splitter.split_documents(documents)

    print(f"Created {len(chunks)} chunks")


    # --------------------------------------
    # CREATE EMBEDDING MODEL
    # --------------------------------------

    embeddings = HuggingFaceEmbeddings(

        model_name="sentence-transformers/all-MiniLM-L6-v2"
    )


    # --------------------------------------
    # CREATE VECTOR DATABASE
    # --------------------------------------

    vector_db = FAISS.from_documents(

        chunks,

        embeddings
    )

    print("PDF successfully processed")


# ==========================================
# QUESTION ANSWERING FUNCTION
# ==========================================

def ask_question(question):

    global vector_db


    # --------------------------------------
    # VALIDATE QUESTION
    # --------------------------------------

    if not question:

        return "Please enter a valid question."


    # --------------------------------------
    # CHECK IF PDF EXISTS
    # --------------------------------------

    if vector_db is None:

        return "Please upload a PDF document first."


    print("Searching PDF...")


    # --------------------------------------
    # SEARCH VECTOR DATABASE
    # --------------------------------------

    docs = vector_db.similarity_search(

        question,

        k=4
    )


    # --------------------------------------
    # COMBINE RETRIEVED TEXT
    # --------------------------------------

    context = "\n\n".join([

        doc.page_content for doc in docs
    ])


    # --------------------------------------
    # CREATE FINAL PROMPT
    # --------------------------------------

    prompt = f"""
You are a helpful AI assistant.

Answer ONLY using the PDF context below.

PDF Context:
{context}

User Question:
{question}
"""


    # --------------------------------------
    # GENERATE AI RESPONSE
    # --------------------------------------

    response = get_llm_response(prompt)

    return response