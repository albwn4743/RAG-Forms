import json
from pathlib import Path

from rag.embedding import embed_text
from rag.build_tool_retrieval import build_retrieval_text
from rag.weaviate_client import client

collection = client.collections.get("ToolLibrary")
tools_folder = Path("genie_tools")

for file in tools_folder.glob("*.json"):
    print(f"\nProcessing {file.name}")
    with open(file, "r", encoding="utf-8") as f:
        data = json.load(f)
    if isinstance(data, dict):
        category = data.get("category", file.stem)
        tools = data.get("tools", [])
    elif isinstance(data, list):
        category = file.stem.replace("_generated", "").replace("_tools", "")
        tools = data
    else:
        print(f"Skipping {file.name}: Unsupported JSON format")
        continue
    for tool in tools:
        retrieval_text = build_retrieval_text(tool, category)
        vector = embed_text(retrieval_text)
        collection.data.insert(
            properties={
                "tool_name": tool.get("tool_name", ""),
                "category": category,
                "description": tool.get("description", ""),
                "retrieval_text": retrieval_text,
                "dependencies": tool.get("dependencies", []),
                "tool_definition": json.dumps(tool, ensure_ascii=False)
            },
            vector=vector
        )

        print(f"Indexed: {tool.get('tool_name', 'Unknown')}")
client.close()