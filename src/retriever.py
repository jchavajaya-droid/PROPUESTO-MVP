import os
from dotenv import load_dotenv
from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import Chroma
from langchain.prompts import ChatPromptTemplate

# Cargar variables de entorno
load_dotenv()

def run_tutor():
    # 1. Cargar la base de datos persistente
    embeddings = OpenAIEmbeddings(model="text-embedding-3-small")
    vector_store = Chroma(
        persist_directory="./db_tutor", 
        embedding_function=embeddings
    )

    # 2. Configurar el LLM (Fase sdd-propose)
    llm = ChatOpenAI(model="gpt-4o", temperature=0)

    # 3. Definir el Prompt de Sistema (Criterios de Aceptación)
    system_prompt = """
    Eres un Tutor Inteligente experto en Inteligencia Artificial. 
    Responde las dudas del estudiante usando ÚNICAMENTE el contexto proporcionado.
    Si la respuesta no está en el contexto, di: 'Lo siento, esa información no está en mi guía actual'.
    Si el contexto incluye código en Prolog o tablas de verdad, inclúyelos en tu explicación.
    
    Contexto: {context}
    """
    
    prompt_template = ChatPromptTemplate.from_messages([
        ("system", system_prompt),
        ("human", "{question}")
    ])

    print("\n🎓 ¡Bienvenido al Tutor de IA! Escribe 'salir' para finalizar.")
    
    while True:
        question = input("\nEstudiante: ")
        if question.lower() in ["salir", "exit", "quit"]:
            break

        # 4. Recuperación (Retrieval)
        # Buscamos los 3 fragmentos más relevantes
        docs = vector_store.similarity_search(question, k=3)
        context = "\n\n".join([doc.page_content for doc in docs])

        # 5. Generación (Augmentation)
        chain = prompt_template | llm
        response = chain.invoke({"context": context, "question": question})

        print(f"\nTutor: {response.content}")

if __name__ == "__main__":
    run_tutor()