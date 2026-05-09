import os
from dotenv import load_dotenv
from langchain_community.document_loaders import PyMuPDFLoader, TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma

# Cargar variables de entorno
load_dotenv()

def run_indexer():
    print("--- Iniciando proceso de Indexación ---")
    
    # 1. Carga de documentos (Infraestructura)
    documents = []
    data_path = "./data/"
    
    for file in os.listdir(data_path):
        file_path = os.path.join(data_path, file)
        if file.endswith(".pdf"):
            loader = PyMuPDFLoader(file_path)
            documents.extend(loader.load())
        elif file.endswith(".pl") or file.endswith(".txt"):
            loader = TextLoader(file_path, encoding='utf-8')
            documents.extend(loader.load())

    # 2. Fragmentación / Chunking (Aplicación - Fase sdd-init)
    # Usamos 600 caracteres con 60 de solapamiento para mantener contexto lógico
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=600, 
        chunk_overlap=60
    )
    chunks = text_splitter.split_documents(documents)
    print(f"Documentos fragmentados en {len(chunks)} trozos.")

    # 3. Creación de Vectores y Persistencia (Infraestructura)
    embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
    
    # Guardamos la base de datos localmente en la carpeta 'db_tutor'
    vector_store = Chroma.from_documents(
        documents=chunks,
        embedding=embeddings,
        persist_directory="./db_tutor"
    )
    
    print("--- Base de datos vectorial creada exitosamente en ./db_tutor ---")

if __name__ == "__main__":
    run_indexer()