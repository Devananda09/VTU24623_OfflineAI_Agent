import json
import streamlit as st

from openai import OpenAI
from tool import Calculator


# Title of the web app

st.title("AI Agent Calculatorrrrr.....")



# 1. Connect to LM Studio local server

client = OpenAI(
    base_url="http://localhost:1234/v1",
    api_key="lm-studio"
)


# 2. Define the Calculator tool schema

tools = [
    {
        "type": "function",
        "function": {
            "name": "Calculator",
            "description": "Perform math operations",
            "parameters": {
                "type": "object",
                "properties": {
                    "a": {
                        "type": "number"
                    },
                    "b": {
                        "type": "number"
                    },
                    "opr": {
                        "type": "string",
                        "enum": ["add", "sub", "mul", "div"]
                    }
                },
                "required": ["a", "b", "opr"]
            }
        }
    }
]


# 3. Input box for user question

user_input = st.text_input(
    "Enter your question:",
    "What is 9 multiplied by 11?"
)


# 4. Button to run the agent

if st.button("Run Agent"):

    messages = [
        {
            "role": "user",
            "content": user_input
        }
    ]


    # 5. Call LM Studio model

    response = client.chat.completions.create(
        model="local-model",
        messages=messages,
        tools=tools
    )


    # 6. Get model response

    msg = response.choices[0].message


    # 7. If the model uses the Calculator tool

    if msg.tool_calls:

        for tool_call in msg.tool_calls:

            if tool_call.function.name == "Calculator":

                args = json.loads(
                    tool_call.function.arguments
                )

                result = Calculator(
                    args["a"],
                    args["b"],
                    args["opr"]
                )

                st.success(
                    f"Calculator Result: {result}"
                )

    else:

        st.write(msg.content)