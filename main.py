from jinja2 import Environment, FileSystemLoader
from openai_resume_calls import get_resume_bullets
import json


# response = get_resume_bullets()

# resume_json = json.loads(response.output_text)

# with open("resume_data.json", "w") as f:
#     json.dump(resume_json, f, indent=2)


with open("resume_data.json", "r") as f:
    resume_json = json.load(f)

env = Environment(loader=FileSystemLoader("."))
template = env.get_template("resume_blank_template.tex")
rendered_tex = template.render(resume=resume_json)
with open("output.tex", "w") as f:
    f.write(rendered_tex)
