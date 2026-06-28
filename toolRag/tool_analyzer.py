import re


def analyze_tool(tool):

    features = {
        "tool_name": tool["tool_name"],
        "module": tool["module"],
        "description": "",
        "parameters": [],
        "keywords": []
    }

    definition = tool["definition"]

    # Clean newlines
    definition = definition.replace("\\n", "\n")

    lines = [
        line.strip()
        for line in definition.splitlines()
        if line.strip()
    ]

    for line in lines:

        if line.startswith("-"):
            continue

        # Description
        if "→" in line:
            description = line.split("→", 1)[1].strip()

            if not features["description"]:
                features["description"] = description

        # Parameters
        if "Key param" in line or "Key params" in line:

            params = re.findall(
                r'([a-zA-Z_][a-zA-Z0-9_]*)',
                line
            )

            features["parameters"].extend(params)

    # Remove duplicates
    features["parameters"] = list(
        set(features["parameters"])
    )

    return features