"""RAG pipeline: load notes -> split -> embed -> retrieve -> generate."""
from pathlib import Path

from langchain_core.documents import Document
from langchain_core.vectorstores import InMemoryVectorStore
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_text_splitters import RecursiveCharacterTextSplitter
from transformers import pipeline

KNOWLEDGE_DIR = Path(__file__).parent / "knowledge"
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
LLM_MODEL = "Qwen/Qwen2.5-0.5B-Instruct"

SYSTEM_PROMPT = (
    "You are a security incident response assistant. "
    "Use only the context given. If the context does not cover something, say so. "
    "Write every step as an instruction to the responder. "
    "Never claim that something has already been observed or done. "
    "Write a short playbook with these headings: "
    "Identification, Containment, Eradication, Recovery, Lessons Learned."
)


def load_documents():
    """Read every markdown file in the knowledge folder."""
    return [
        Document(page_content=path.read_text(encoding="utf-8"),
                 metadata={"source": path.name})
        for path in sorted(KNOWLEDGE_DIR.glob("*.md"))
    ]


def build_vector_store():
    """Split the notes into chunks and store one embedding per chunk."""
    splitter = RecursiveCharacterTextSplitter(chunk_size=600, chunk_overlap=80)
    chunks = splitter.split_documents(load_documents())
    embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)
    return InMemoryVectorStore.from_documents(chunks, embeddings)


def retrieve(store, incident, k=4):
    """Return the k chunks closest in meaning to the incident description."""
    return store.similarity_search(incident, k=k)


def load_llm():
    return pipeline("text-generation", model=LLM_MODEL)


def generate_playbook(llm, incident, chunks):
    """Put the retrieved chunks into the prompt and ask the model to write."""
    context = "\n\n".join(chunk.page_content for chunk in chunks)
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user",
         "content": f"Context:\n{context}\n\nIncident:\n{incident}"},
    ]
    output = llm(messages, max_new_tokens=600, do_sample=False)
    return output[0]["generated_text"][-1]["content"]
