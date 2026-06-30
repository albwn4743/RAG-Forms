from fastapi import FastAPI
from pydantic import BaseModel

from rag.search_tools import search_tools

app = FastAPI()


class SearchRequest(BaseModel):
    query: str


@app.post("/rag/search")
def search(request: SearchRequest):
    results = search_tools(
        query=request.query,
        limit=5,
        # min_score=0.60 
    )

    if not results:
        return {
            "success": False,
            "message": "No matching tools found."
        }

    return {
        "success": True,
        "count": len(results),
        "results": results
    }