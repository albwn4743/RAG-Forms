from pathlib import Path


def build_retrieval_text(tool, source_file):
    category = Path(source_file).stem.replace("_", " ")

    parts = [
        f"Category: {category}",
        f"Tool Name: {tool.get('tool_name','')}",
        f"Description: {tool.get('description','')}",
    ]

    if tool.get("parameters"):
        parts.append("Parameters:")
        for p in tool["parameters"]:
            parts.append(
                f"{p['name']}: {p.get('description','')}"
            )

    return "\n".join(parts)