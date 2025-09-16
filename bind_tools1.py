import datetime
from langchain_openai import AzureChatOpenAI
from langchain.tools import Tool

# 1. Define your tools
def get_current_time():
    """Returns the current time."""
    return datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")

def multiply(a: int, b: int) -> int:
    """Multiply two integers.

    Args:
        a: The first integer.
        b: The second integer.
    """
    return a * b

time_tool = Tool(
    func=get_current_time,
    name="get_time",
    description="Useful for getting the current time.",
)

multiply_tool = Tool(
    func=multiply,
    name="multiply_numbers",
    description="Useful for multiplying two integers.",
)

tools = [time_tool, multiply_tool]

# 2. Initialize AzureChatOpenAI
endpoint = "https://charlesopenai1.openai.azure.com/"
model_name = "gpt-4o-mini"
deployment = "gpt-4o-mini"

subscription_key = "SUB_KEY"

llm = AzureChatOpenAI(
    azure_deployment="gpt-4o-mini",
    api_version="2025-02-01-preview",
    temperature=0,
    max_tokens=None,
    timeout=None,
    max_retries=2,
    api_key=subscription_key,
    azure_endpoint=endpoint,
)

# 3. Bind the tools
llm_with_tools = llm.bind_tools(tools)

# 4. Use the bound callable in a chain

from langchain.prompts import ChatPromptTemplate

prompt = ChatPromptTemplate.from_messages([
    ("user", "{input}")
])

chain = prompt | llm_with_tools

# Example 1: Requesting the time (model might choose to use get_time)
result1 = chain.invoke({"input": "What is the current time?"})
print("Result 1:", result1)

# Example 2: Asking to multiply numbers (model might choose to use multiply_numbers)
result2 = chain.invoke({"input": "Multiply 5 and 10."})
print("Result 2:", result2)

# Example 3: Asking a question that doesn't require tools
result3 = chain.invoke({"input": "What is the capital of France?"})
print("Result 3:", result3)