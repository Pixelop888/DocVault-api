from fastapi import FastAPI, HTTPException
from pydantic import BaseModel,Field
from datetime import datetime, timezone

app=FastAPI()
class DocumentCreate(BaseModel):
    title:str=Field (...,min_length=1,max_length=100)
    content:str=Field (...,max_length=10000)

class DocumentResponse(BaseModel):
    id:int
    title:str #yha nhi kia since already validated above while creating
    content:str
    created_at:datetime
counter = 0
item=[]
@app.get('/health',status_code=200)
def get_detail():
    return {"status":"ok"}
@app.post("/documents",status_code=201,response_model=DocumentResponse)
def create(cr:DocumentCreate):
    global counter
    counter = counter +1
    Document={}
    Document["id"]=counter
    Document["title"]=cr.title
    Document["content"]=cr.content
    Document["created_at"]=datetime.now(timezone.utc)
    item.append(Document)
    return Document

@app.get("/documents/{id}",status_code=200)
def get_document(id:int):
    for doc in item:
        if doc["id"] == id:
            return doc
    raise HTTPException(
        status_code=404,
        detail="no document with this id was created"
    )