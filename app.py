import streamlit as st
from langchain.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain.llms import Ollama

# Initialize the Ollama model with a specific model version (llama3.1:8b)
model= Ollama(model="llama3:8b")

# Define a generic prompt template for language translation
generic_template= "Translate the following into {language}:"

# Create a chat-based prompt template using the defined generic template
prompt= ChatPromptTemplate.from_messages(
    [("system",generic_template),("user","{text}")]
)

# Set up the output parser to process the model's output as a string
parser=StrOutputParser()

# Chain the prompt, model, and parser together
chain=prompt | model | parser

# Streamlit app interface begins
st.title("Language Translator Web-App")

# Create input fields for users to type the text and the target translation language
input_text=st.text_input("Type the word or sentence","Hello")
input_language=st.text_input("Translation Language","Hindi")


# Define a button that will trigger the translation process
if st.button("Translate"):
    try:
        # Invoke the chain of prompt, model, and parser to generate the translated output
        translated_output=chain.invoke({"language": input_language, "text": input_text})

        st.write("**Translated Output**",translated_output)

    except Exception as e:
        st.error(f"Error During Translation :{e}")

