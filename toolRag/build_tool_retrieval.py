from pathlib import Path


def build_retrieval_text(tool: dict, source_file: str) -> str:
    """
    Build retrieval text for semantic search.
    """

    source_name = Path(source_file).stem.replace("_", " ")

    parts = [
        f"Category: {source_name}",
        f"Tool Name: {tool['tool_name']}",
        f"Description: {tool['description']}"
    ]

    return "\n\n".join(parts)