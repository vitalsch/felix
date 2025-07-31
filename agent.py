
from langchain_ollama import OllamaLLM
from langchain.agents import initialize_agent
from langchain.agents.agent_types import AgentType
from langchain.memory import ConversationBufferMemory
from tools import tools

llm = OllamaLLM(
    model="llama3:70b",
    temperature=0.3,
    base_url="http://localhost:11434"
)

memory = ConversationBufferMemory(memory_key="chat_history")

agent = initialize_agent(
    tools=tools,
    llm=llm,
    agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
    verbose=True,
    memory=memory
)
