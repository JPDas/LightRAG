import asyncio

from lightrag import LightRAG, QueryParam

from langchain_community.document_loaders import PyPDFDirectoryLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from lightrag.llm.openai import gpt_4o_mini_complete, openai_embed

import fitz
import os
from dotenv import load_dotenv

load_dotenv()

WORKING_DIR = "./content"


if not os.path.exists(WORKING_DIR):
    os.mkdir(WORKING_DIR)

# Constants
TEXT_CHUNK_SIZE = 1000
TEXT_CHUNK_OVERLAP = 100

# Initialize text splitter
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=TEXT_CHUNK_SIZE,
    chunk_overlap=TEXT_CHUNK_OVERLAP,
    separators=["\n\n", "\n", " ", "?", "!", ","]
)

pdf_doc = fitz.open("Introduction to Machine Learning with Python.pdf")
cleaned_text = ""
for page in pdf_doc:
    cleaned_text += page.get_text()

texts = text_splitter.split_text(cleaned_text)

async def rag_init():
    rag = LightRAG(
        working_dir=WORKING_DIR,
        llm_model_func=gpt_4o_mini_complete,
        embedding_func=openai_embed # Injected OpenAI embedding function
    )
    await rag.initialize_storages()
    return rag

rag = asyncio.run(rag_init())

#Insert Data
for text in texts:
    rag.insert(text)

print(rag.query("what is Anaconda?", param=QueryParam(mode="hybrid")))