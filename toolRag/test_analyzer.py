import json

from toolRag.build_tool_retrieval import (
    build_tool_retrieval_text
)

with open(
    "tools/ui_tools.json",
    encoding="utf-8"
) as f:

    tools = json.load(f)

for tool in tools:

    retrieval_text = build_tool_retrieval_text(tool)

    print("=" * 80)
    print(retrieval_text)