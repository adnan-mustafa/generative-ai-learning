import truststore
truststore.inject_into_ssl()

import os

from langchain.chat_models import init_chat_model
model=init_chat_model("groq:openai/gpt-oss-120b",temperature=0)
# reply=model.invoke("How many days are in a leap year?")
# print(reply.content)
# print(reply.text)
# print(reply)

policy=(
    "Leave policy of Orchid Robotics (updated 1 March 2026): every employee gets 24 paid "
    "leave days per year. Up to 12 unused days carry over to the next year. Leave of more "
    "than 5 days in a row needs approval from the department head."
)

question="How many unused leave days can an Orchid Robotics employee carry over?"
# question="How many sick leave days can an Orchid Robotics employee take?"

print("Without context:",model.invoke(question).text)

prompt=f"Answer using only this context.\n\nContext:{policy}\n\nQuestion:{question}"

print("With context:",model.invoke(prompt).text)