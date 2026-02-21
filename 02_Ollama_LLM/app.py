#streamlit + langchain + ollama (gemma2:2b)
import os
import streamlit as st
# Import ollama LLM from langcahin community pacakage
from langchain_community.llms import Ollama

#import prompt template to structure input
from langchain_core.prompts import ChatPromptTemplate

# Import output parser to convert model output into string
from langchain_core.output_parsers import StrOutputParser

# Step 1 : Craetes prompt templates
# This defines how the AI should behave and how it receives user input 

prompt = ChatPromptTemplate.from_messages(
    [
        # System message defines AI behaviour
        ("system","You are a input assistant. Please respond clearly to the questions asked."),
        # User message contains placeholder {question}
        ("human","Question : {question}")
    ]
)

# Step 2: Streamlit App UI
# App Title
st.title(" Langchain with gemma model (ollama)")
input_text = st.text_input("What question do you have in you mind ")

#Step 3: Load ollama model
#Load local gemma model
llm = Ollama(model="gemma2:2b")

#convert model output to string
output_parser = StrOutputParser()

# creates langchain pipeline (Prompts -> Model -> Output parser)
chain = prompt | llm | output_parser 

# Run model when user inputs questions
if(input_text):
    response = chain.invoke({"question" : input_text})
    st.write(response)

st.sidebar.title("Settings")

temperature = st.sidebar.slider("Temperature", 0.0, 1.0, 0.7)

llm = Ollama(model="gemma2:2b", temperature=temperature)