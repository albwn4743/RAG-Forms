IGNORE_TYPES = {
    "AData",
    "Validation",
    "Required",
    "Regex",
    "mask",
    "Base64",
    "Selectable"
}

WORKFLOW_KEYWORDS = {
    "workflow",
    "clicked",
    "startload",
    "valuechanged",
    "success",
    "submit"
}


def analyze_form(form):
    features = {
        "control_types": set(),
        "texts": set(),
        "placeholders": set(),
        "workflow_names": set(),
        "trigger_names": set()
    }
    walk(form, features)
    return {
        key: sorted(list(value))
        for key, value in features.items()
    }
def walk(node, features):
    if isinstance(node, dict):
        for key, value in node.items():
            if key == "type" and isinstance(value, str):
                if value not in IGNORE_TYPES:
                    features["control_types"].add(
                        value
                    )
            elif key == "text" and isinstance(value, str):
                text = value.strip()
                if text:
                    features["texts"].add(
                        text
                    )
            elif key == "placeholder" and isinstance(value, str):
                placeholder = value.strip()
                if placeholder:
                    features["placeholders"].add(
                        placeholder
                    )
            elif key == "name" and isinstance(value, str):
                name_lower = value.lower()
                if any(
                    keyword in name_lower
                    for keyword in WORKFLOW_KEYWORDS
                ):
                    features["workflow_names"].add(
                        value
                    )
            elif key == "triggerName" and isinstance(value, str):
                features["trigger_names"].add(
                    value
                )
            walk(value, features)
    elif isinstance(node, list):
        for item in node:
            walk(item, features)