import requests
import streamlit as st



def get_ollama_response(input_text):
    try:
        response = requests.post(
            "http://localhost:8000/poem/invoke",
            json={"input": {"topic": input_text}},
            timeout=15,
        )
    except requests.RequestException as e:
        return f"Request failed: {e}"

    if not response.ok:
        return f"Server error {response.status_code}: {response.text}"

    try:
        data = response.json()
    except ValueError:
        return f"Invalid JSON response: {response.text}"

    return data.get("output", "(no output)")

    ## streamlit framework

st.title('Langchain Demo With LLAMA2 API')

input_text1=st.text_input("Write a poem on")


if input_text1:
    st.write(get_ollama_response(input_text1))