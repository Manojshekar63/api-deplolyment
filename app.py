from fastapi import FastAPI
from langchain.prompts import ChatPromptTemplate

from langserve import add_routes
import uvicorn
import os
from langchain_community.llms import Ollama
from dotenv import load_dotenv

load_dotenv()



app=FastAPI(
    title="Langchain Server",
    version="1.0",
    description="A simple API Server"
)


@app.get("/")
def read_root():
    return {"message": "Langserve API running. See /docs for endpoints."}


##ollama llama2
llm=Ollama(model="llama2")


prompt2=ChatPromptTemplate.from_template("Write me an poem about {topic} for a 5 years child with 100 words")



add_routes(
    app,
    prompt2|llm,
    path="/poem"


)


if __name__=="__main__":
    uvicorn.run(app,host="localhost",port=8000)
