import os
import json
from openai import AzureOpenAI
from datetime import datetime
from zoneinfo import ZoneInfo

endpoint = "https://charlesopenai1.openai.azure.com/"
model_name = "gpt-4o-mini"
deployment = "gpt-4o-mini"

subscription_key = "SUB_KEY"

# Initialize the Azure OpenAI client
client = AzureOpenAI(
    azure_endpoint = endpoint, 
    api_key=subscription_key,  
    api_version="2025-02-01-preview"
)

# Define the deployment you want to use for your chat completions API calls

deployment_name = deployment

def get_current_date():
    print("\n" + "calling get_current_date()")
    return datetime.now().strftime("%Y-%m-%d")



def run_conversation():
    # Initial user message
    messages = [{"role": "user", "content": "What is the date of today?"}]

    # Define the function for the model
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

    # First API call: Ask the model to use the function
    response = client.chat.completions.create(
        model=deployment_name,
        messages=messages,
        tools=tools,
        tool_choice="auto",
    )

    # Process the model's response
    response_message = response.choices[0].message
    messages.append(response_message)

    print("Model's response:")  
    print(response_message) 

    # Handle function calls
    if response_message.tool_calls:
        tool_call = response_message.tool_calls[0]
        function_args = json.loads(tool_call.function.arguments)
        #print(f"Function arguments: {function_args}")  
        time_response = get_current_date()
        messages.append({
            "tool_call_id": tool_call.id,
            "role": "tool",
            "name": "get_current_date",
            "content": time_response,
        })
    else:
        print("No tool calls were made by the model.")  

    # Second API call: Get the final response from the model
    final_response = client.chat.completions.create(
        model=deployment_name,
        messages=messages,
    )

    return final_response.choices[0].message.content

# Run the conversation and print the result
print("\n" + run_conversation())