import json
from pathlib import Path

from rag.weaviate_client import client
from rag.embedding import embed_text
from toolRag.build_tool_retrieval import build_retrieval_text

COLLECTION_NAME = "ToolLibrary"

collection = client.collections.get(COLLECTION_NAME)

# Folder containing all JSON files
DATA_FOLDER = Path("tools")

if not DATA_FOLDER.exists():
    raise FileNotFoundError(f"Folder not found: {DATA_FOLDER.resolve()}")

json_files = sorted(DATA_FOLDER.glob("*.json"))

print(f"\nFound {len(json_files)} JSON files.\n")

total_tools = 0

try:

    for json_file in json_files:

        print("=" * 70)
        print(f"Processing : {json_file.name}")

        with open(json_file, "r", encoding="utf-8") as f:
            data = json.load(f)

        # ---------------------------------------------------
        # Support BOTH formats
        #
        # Format 1:
        # [
        #   {...},
        #   {...}
        # ]
        #
        # Format 2:
        # {
        #   "category": "...",
        #   "tools": [...]
        # }
        # ---------------------------------------------------

        if isinstance(data, list):
            tools = data

        elif isinstance(data, dict):
            tools = data.get("tools", [])

        else:
            print(f"Skipping {json_file.name} (Unsupported JSON format)")
            continue

        print(f"Found {len(tools)} tools")

        indexed = 0

        for tool in tools:

            # ---------------------------------------------
            # Normalize field names
            # ---------------------------------------------

            tool_name = (
                tool.get("tool_name")
                or tool.get("name")
            )

            description = (
                tool.get("description")
                or tool.get("purpose")
            )

            if not tool_name or not description:
                print(f"Skipping invalid tool: {tool}")
                continue

            normalized_tool = {
                "tool_name": tool_name,
                "description": description,
            }

            retrieval_text = build_retrieval_text(
                normalized_tool,
                json_file.name,
            )

            embedding = embed_text(retrieval_text)

            collection.data.insert(
                properties={
                    "tool_name": tool_name,
                    "description": description,
                    "source_file": json_file.stem,
                    "retrieval_text": retrieval_text,
                },
                vector=embedding,
            )

            indexed += 1
            total_tools += 1

        print(f"Indexed {indexed} tools from {json_file.name}")

    print("\n" + "=" * 70)
    print(f"Successfully indexed {total_tools} tools.")
    print("=" * 70)

finally:
    client.close()