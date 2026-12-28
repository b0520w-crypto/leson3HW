from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.staticfiles import StaticFiles
from openai import OpenAI
from dotenv import load_dotenv
import truststore

truststore.inject_into_ssl()
app=FastAPI()
load_dotenv()
import os

print("API key loaded:", bool(os.getenv("OPENAI_API_KEY")))
client = OpenAI()

@app.get("/models")
def get_models():
    models= ["gpt-5.4","gpt-5.4-mini"]
    return models


class ChatRequest (BaseModel):
    model: str
    message: str 

@app.post("/chat")
def chat(request:ChatRequest):
    response=client.responses.create(
         model=request.model,
         input=request.message
    )
    return response.output_text
   
app.mount("/", StaticFiles(directory="static", html=True), name="static")
