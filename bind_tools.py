from langchain_openai import AzureChatOpenAI
import datetime
from pydantic import BaseModel, Field

endpoint = "https://charlesopenai1.openai.azure.com/"
model_name = "gpt-4o-mini"
deployment = "gpt-4o-mini"

subscription_key = "SUB_KEY"

llm = AzureChatOpenAI(
    azure_deployment=deployment,
    api_version="2025-02-01-preview",
    temperature=0,
    max_tokens=None,
    timeout=None,
    max_retries=2,
    api_key=subscription_key,
    azure_endpoint=endpoint,
)

def get_current_date():
    return datetime.datetime.now().strftime("%Y-%m-%d")

tools = [
        {
            "type": "function",
            "function": {
                "name": "get_current_date",
                "description": "If user ask What is the date of today, use this tool",
                "parameters": {
                    "type": "object",
                    "properties": {},
                    "required": [],
                },
            }
        }
    ]

bind_llm = llm.bind_tools(tools)

result = bind_llm.invoke("What is the date of today?")
print(result)