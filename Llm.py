from langchain_openai import ChatOpenAI
from langchain_community.chat_models import ChatOllama
from dotenv import load_dotenv

load_dotenv()


def openrouterLlm():
    return ChatOllama(
        model="llama3.2:3b",
        base_url="http://localhost:11434"
    )
    # return ChatOpenAI(
    #     model="deepseek/deepseek-chat-v3.1",
    #     apiKey=os.getenv("OPENROUTER_API_KEY"),
    #     baseUrl="https://openrouter.ai/api/v1",
    #     temperature=0,
    # )
