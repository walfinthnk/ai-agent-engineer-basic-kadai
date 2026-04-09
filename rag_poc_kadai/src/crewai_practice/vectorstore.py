from pathlib import Path
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import FAISS
from dotenv import load_dotenv

load_dotenv()

INDEX_DIR = Path("data/faiss_index")
DOCS_PATH = Path("docs/sample.txt")

def build_or_load_vectorstore(force_reindex=False):
   embeddings = OpenAIEmbeddings()

   if INDEX_DIR.exists() and not force_reindex:
      return FAISS.load_local(INDEX_DIR, embeddings, allow_dangerous_deserialization=True)

   text = DOCS_PATH.read_text(encoding="utf-8")
   chunks = [line.strip() for line in text.splitlines() if line.strip()]

   vectorstore = FAISS.from_texts(chunks, embeddings)
   vectorstore.save_local(INDEX_DIR)
   return vectorstore