"""
LangChain Basics - Building LLM Applications
Study notes on AI development
"""

from langchain_openai import ChatOpenAI
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# Initialize LLM
llm = ChatOpenAI(
    model="gpt-4",
    temperature=0.7
)

# Simple chain
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a helpful assistant."),
    ("human", "{input}")
])

chain = prompt | llm | StrOutputParser()

# Invoke
response = chain.invoke({"input": "What is Python?"})
print(response)

# With memory (conversation)
from langchain.memory import ConversationBufferMemory
from langchain.chains import ConversationChain

memory = ConversationBufferMemory()
conversation = ConversationChain(
    llm=llm,
    memory=memory,
    verbose=True
)

# Multiple turns
conversation.predict(input="Hi, I'm learning LangChain")
conversation.predict(input="What are the main concepts?")
conversation.predict(input="Tell me more about chains")

# Structured output
from pydantic import BaseModel, Field

class Topic(BaseModel):
    name: str = Field(description="Topic name")
    difficulty: str = Field(description="beginner/intermediate/advanced")
    summary: str = Field(description="Brief summary")

structured_llm = llm.with_structured_output(Topic)
result = structured_llm.invoke("Tell me about Python decorators")
print(f"Topic: {result.name}, Level: {result.difficulty}")

# Updated: 2025-02-19
