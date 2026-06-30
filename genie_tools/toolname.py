import os
import json

TOOLS_FOLDER = r"D:\RAG\genie_tools"

tool_names = []

for root, _, files in os.walk(TOOLS_FOLDER):
    for file in files:
        if not file.endswith(".json"):
            continue

        file_path = os.path.join(root, file)

        try:
            with open(file_path, "r", encoding="utf-8") as f:
                data = json.load(f)

            # -------------------------------
            # Case 1: {"category": "...", "tools": [...]}
            # -------------------------------
            if isinstance(data, dict):
                if "tools" in data:
                    for tool in data["tools"]:
                        if "tool_name" in tool:
                            tool_names.append(tool["tool_name"])

            # -------------------------------
            # Case 2 & 3: [...]
            # -------------------------------
            elif isinstance(data, list):
                for item in data:

                    # Case 2
                    if isinstance(item, dict) and "tools" in item:
                        for tool in item["tools"]:
                            if "tool_name" in tool:
                                tool_names.append(tool["tool_name"])

                    # Case 3
                    elif isinstance(item, dict) and "tool_name" in item:
                        tool_names.append(item["tool_name"])

        except Exception as e:
            print(f"Error reading {file}: {e}")

tool_names = sorted(set(tool_names))

print(f"\nTotal tools found: {len(tool_names)}\n")

for tool in tool_names:
    print(tool)