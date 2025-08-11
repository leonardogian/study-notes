"""
RAG - Retrieval Augmented Generation
Study notes on knowledge-enhanced AI
"""

from langchain_openai import OpenAIEmbeddings, ChatOpenAI
from langchain_community.vectorstores import Chroma
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.runnables import RunnablePassthrough
from langchain_core.output_parsers import StrOutputParser

# Initialize embeddings
embeddings = OpenAIEmbeddings(model="text-embedding-3-small")

# Sample documents
documents = [
    "Python is a high-level programming language.",
    "FastAPI is a modern web framework for Python.",
    "LangChain helps build LLM applications.",
    "RAG combines retrieval with generation.",
    "Vector databases store embeddings for semantic search."
]

# Split documents
text_splitter = RecursiveCharacterTextSplitter(
    chunk_size=500,
    chunk_overlap=50
)
chunks = text_splitter.create_documents(documents)

# Create vector store
vectorstore = Chroma.from_documents(
    documents=chunks,
    embedding=embeddings,
    persist_directory="./chroma_db"
)

# Create retriever
retriever = vectorstore.as_retriever(
    search_type="similarity",
    search_kwargs={"k": 3}
)

# RAG prompt
template = """Answer based on the context below.

Context:
{context}

Question: {question}

Answer:"""

prompt = ChatPromptTemplate.from_template(template)

# Build RAG chain
llm = ChatOpenAI(model="gpt-4", temperature=0)

def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

rag_chain = (
    {"context": retriever | format_docs, "question": RunnablePassthrough()}
    | prompt
    | llm
    | StrOutputParser()
)

# Query
response = rag_chain.invoke("What is FastAPI?")
print(response)

# With sources
from langchain_core.runnables import RunnableParallel

rag_with_sources = RunnableParallel(
    {"context": retriever, "question": RunnablePassthrough()}
).assign(answer=prompt | llm | StrOutputParser())

# Updated: 2025-08-11
