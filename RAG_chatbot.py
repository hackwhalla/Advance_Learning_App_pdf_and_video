import os
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.prompts import MessagesPlaceholder
from langchain_chroma import Chroma
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from langchain_community.document_loaders import PyPDFLoader
from langchain_google_genai import ChatGoogleGenerativeAI
import re
from dotenv import load_dotenv
load_dotenv()


import warnings
warnings.filterwarnings('ignore')

def embedding_chroma_db(file_path,embedding):
  # Persistent Chroma store
  loader = PyPDFLoader(file_path)
  vectorstore = Chroma(persist_directory="./chroma_store", embedding_function=embedding)

  pages = []
  batch_size = 10

  for doc in loader.lazy_load():
      pages.append(doc)
      if len(pages) >= batch_size:
          vectorstore.add_documents(pages)
          print(f"✅ {len(pages)} pages added to Chroma.")
          pages = []

  # Remaining pages (<10)
  if pages:
      vectorstore.add_documents(pages)
      print(f"✅ Final batch of {len(pages)} pages added.")

  #vectorstore.persist()
  print("💾 All embeddings saved persistently.")
  return vectorstore


def similarity_search(vectorstore, query):
  results = vectorstore.similarity_search(query, k=3)
  only_texts = [doc.page_content for doc in results]
  return only_texts


def query_llm(only_texts, query,llm):

    system_prompt = (
        f"""You are an assistant for question answering tasks.
        Use the following pieces of retrieved context to answer the question
        If you don't know the answer, say that you don't know.
        Use minimun sentences maximum and keep the answer concise.
        you can also use ascii characters for diagrams and symbols.
        check if the question is related to the previous chats then answer it according to it.
        and after the english answer make another section 'Hinglish explaination:  ' in this section explain the answer you give in hinglish with example.
        \n\n
        context: {only_texts}""")
    messages=[SystemMessage(content=system_prompt)]
    messages.append(HumanMessage(content=query))
    result = llm.invoke(messages)
    result = result.content
    clean_text = result

    # Remove markdown bold/italic (**text**, *text*)
    clean_text = re.sub(r'\*\*|\*', '', clean_text)
    clean_text = clean_text.replace('#', '')
    messages.append(AIMessage(content=clean_text))
    return clean_text


def load(file_path):
  llm = ChatGoogleGenerativeAI(
      model="gemini-2.5-flash",  # or gemini-1.5-pro for higher reasoning
      temperature=0.3)
  embedding = HuggingFaceEmbeddings(model_name = 'sentence-transformers/all-MiniLM-L6-v2')

  # Persistent Chroma store
  loader = PyPDFLoader(file_path)
  vectorstore = Chroma(persist_directory="./chroma_store", embedding_function=embedding)

  pages = []
  batch_size = 10

  for doc in loader.lazy_load():
      pages.append(doc)
      if len(pages) >= batch_size:
          vectorstore.add_documents(pages)
          print(f"✅ {len(pages)} pages added to Chroma.")
          pages = []

  # Remaining pages (<10)
  if pages:
      vectorstore.add_documents(pages)
      print(f"✅ Final batch of {len(pages)} pages added.")

  #vectorstore.persist()
  print("💾 All embeddings saved persistently.")
  return llm,embedding,vectorstore



if __name__ == "__main__":
    pdf = "POWER SYSTEMS-II-reference-book-4_removed.pdf"
    llm,embedding,vectorstore = load(pdf)
    chat = True
    while chat:
        query = input("Enter your query: ")
        if query == "exit":
            chat = False
            print("Exiting the chat.")
        only_texts = similarity_search(vectorstore, query)
        result = query_llm(only_texts, query,llm)
        print(result)