from fastapi import FastAPI
from pydantic import BaseModel

from rag.search import search_forms
from rag.retrieve_template import retrieve_templates

app = FastAPI()
class SearchRequest(BaseModel):
    query: str

@app.post("/rag/search")
def search(request: SearchRequest):
    results = search_forms(request.query)
    if not results:
        return {
            "success": False,
            "message": "No matching template found"
        }
    templates = retrieve_templates(results)
    response=[]
    for result, template in zip(results,templates):
        if result.metadata.score>=0.61:
            response.append({
            "form_id": result.properties["form_id"],
            # "distance": result.metadata.distance,
            "score": result.metadata.score,
            "template": template
        })
    return response