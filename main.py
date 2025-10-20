from jinja2 import Environment, FileSystemLoader
from openai_resume_calls import get_resume_bullets

response = get_resume_bullets()





print(response.output_text)
# resume_json = json.loads(response.output_text)


