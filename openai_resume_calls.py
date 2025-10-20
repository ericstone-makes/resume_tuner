from openai import OpenAI
from dotenv import load_dotenv
import os
import json_formats
import json



def get_resume_bullets():
    load_dotenv()

    client = OpenAI(api_key=os.environ["OPEN_API_KEY"])
    with open("prompt.txt", "r") as file:
        prompt = file.readlines()
    with open("work_history.txt", "r") as file:
        work_history = file.readlines()
    with open("example_job.txt", "r") as file:
        job_description = file.readlines()

    response = client.responses.parse(
        model="gpt-5-nano",
        instructions=f"{prompt} {work_history}",
        input=f"{job_description}",
        store=True,
        #   summary="detailed",
        service_tier="default",
        text_format = json_formats.Resume,
    )
    return response
