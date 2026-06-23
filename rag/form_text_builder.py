def build_retrieval_text(form):
    sections = []
    fields = []
    for section in form.get("sections", []):
        sections.append(
            section["name"]
        )
        fields.extend(
            section.get("fields", [])
        )
    return f"""
Form Name: {form['name']}
Type: {form['type']}
Description:
{form['description']}
Sections:
{chr(10).join(sections)}
Fields:
{chr(10).join(fields)}
Tags:
{chr(10).join(form['tags'])}
""".strip()