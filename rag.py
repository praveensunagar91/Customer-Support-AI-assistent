from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_community.document_loaders import TextLoader
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import FAISS
from dotenv import load_dotenv


load_dotenv()

embedding_model = GoogleGenerativeAIEmbeddings(model="gemini-embedding-001")


#load the document
load_doc = TextLoader("data/customer_Faq.txt",encoding="utf-8")

loaded_docs = load_doc.load()


#breadk documnets into chunks
load_chunks = RecursiveCharacterTextSplitter(
    chunk_size=100,
    chunk_overlap=50
)
loaded_chunks = load_chunks.split_documents(loaded_docs)


#generate embeddings
load_vectors = FAISS.from_documents(
    documents=loaded_chunks,
    embedding=embedding_model
)

#generates retrival
loaded_retrivers = load_vectors.as_retriever(
    search_type = "similarity",
    search_kwargs = {"k":3}
)

#format docs
def format_doc(documents):
    return "\n\n".join([doc.page_content for doc in documents])


def search_knowledge(query:str):

    results = loaded_retrivers.invoke(query)

    if not results:
        return {
            "found": False,
            "context": "",
            "sources": []
        }
    #final context
    context = format_doc(results)

    return{
        "found":True,
        "context":context,
        "sources": ["customer_Faq.txt"]
    }
