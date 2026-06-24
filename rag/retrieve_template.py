from rag.template_loader import load_template

def retrieve_templates(results):

    templates = []

    for result in results:

        form_id = result.properties["form_id"]

        template = load_template(form_id)

        templates.append(template)

    return templates