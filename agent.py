import json
from openai import OpenAI
from tool import Calculator

# 1. Connect to LM Studio's local OpenAI server

client = OpenAI(
    base_url="http://localhost:1234/v1",
    api_key="lm-studio"
)

# 2. Define the tool schema in OpenAI format

tools = [
    {
        "type": "function",
        "function": {
            "name": "Calculator",
            "description": "Perform arithmetic calculations on two numbers",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {
                        "type": "number",
                        "description": "First number"
                    },
                    "b": {
                        "type": "number",
                        "description": "Second number"
                    },
                    "opr": {
                        "type": "string",
                        "enum": ["add", "sub", "mul", "div"],
                        "description": "Operation to perform"
                    }
                },
                "required": ["a", "b", "opr"]
            }
        }
    }
]

# 3. User message

msg = [
    {
        "role": "user",
        "content": "What is 9 multiplied by 11"
    }
]

# 4. Request completion from LM Studio

response = client.chat.completions.create(
    model="local-model",
    messages=msg,
    tools=tools
)

# 5. Process the model's response & tool calls

message = response.choices[0].message

if message.tool_calls:

    for tool_call in message.tool_calls:

        if tool_call.function.name == "Calculator":

            args = json.loads(tool_call.function.arguments)

            result = Calculator(
                args["a"],
                args["b"],
                args["opr"]
            )

            print(f"Calculator Result: {result}")

else:
    print(message.content)