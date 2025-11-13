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


def query_llm(notes, query,llm):

    system_prompt = (
        f"""You are an assistant for question answering tasks.
        Use the following pieces of retrieved context to answer the question
        If you don't know the answer, say that you don't know.
        Use minimun sentences maximum and keep the answer concise.
        you can also use ascii characters for diagrams and symbols.
        check if the question is related to the previous chats then answer it according to it.
        and after the english answer make another section 'Hinglish explaination:  ' in this section explain the answer you give in hinglish with example.
        \n\n
        Notes: {notes}""")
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



def load():
  llm = ChatGoogleGenerativeAI(
      model="gemini-2.5-flash",  # or gemini-1.5-pro for higher reasoning
      temperature=0.3)
  return llm


"""if __name__ == "__main__":
    pdf = "POWER SYSTEMS-II-reference-book-4_removed.pdf"
    llm = load()
    chat = True
    while chat:
        query = input("Enter your query: ")
        if query == "exit":
            chat = False
            print("Exiting the chat.")
        result = query_llm(only_texts, query,llm)
        print(result)"""