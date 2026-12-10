"""THE BRAIN: a normal LangChain chat model, pointed at OpenRouter."""
from langchain_openai import ChatOpenAI
from . import config

llm = ChatOpenAI(
    model=config.MODEL_NAME,                 # e.g. "openai/gpt-4o-mini"
    api_key=config.OPENROUTER_API_KEY,       # your OpenRouter key
    base_url=config.OPENROUTER_BASE_URL,     # OpenRouter speaks the OpenAI API
    temperature=0,                           # 0 = least random, best for tools
)

# Quick test:  print(llm.invoke("Say hi").content)
