def build_retrieval_text(form_id,features):
    parts = []
    parts.append(f"Form ID: {form_id}")
    if features["texts"]:
        parts.append("Texts:\n"+ "\n".join(features["texts"]))
    if features["placeholders"]:
        parts.append("Placeholders:\n"+ "\n".join(features["placeholders"]))
    if features["control_types"]:
        parts.append("Controls:\n"+ "\n".join(features["control_types"]))
    if features["workflow_names"]:
        parts.append("Workflows:\n"+ "\n".join(features["workflow_names"]))
    if features["trigger_names"]:
        parts.append("Triggers:\n"+ "\n".join(features["trigger_names"]))
    return "\n\n".join(parts)