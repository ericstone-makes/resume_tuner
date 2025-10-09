from openai import OpenAI
from dotenv import load_dotenv
import os
import json_formats
import json
from jinja2 import Environment, FileSystemLoader

load_dotenv()



client = OpenAI(api_key=os.environ["OPEN_API_KEY"])
with open("work_history.txt", "r") as file:
    work_history = file.readlines()

response = client.responses.parse(
    model="gpt-5-nano",
    instructions=f"Use my job history to tailor a resume to provided job descriptions. Include skills, tools, etc in the skills section. Write bullet points for jobs that demonstrate ability to fill job description. {work_history}",
    input="Resident Service Engineer - Salt Lake City 100% On-site Sunday-Thursday 6pm-2:30am About Packsize: Packsize is redefining the way businesses and their customers use and experience packaging around the world. We build the technology, design the right solutions, and automate the processes that propel the industry forward. To us, packaging is much more than a box—it’s delivering what’s right for our customers, their customers, our people, and the planet. About the role: A Packsize Resident Service Engineer will install, configure, and maintain Packsize equipment solutions onsite at a designated customer’s facilities. They must be a creative problem solver with the ability to identify, analyze, maintain, and repair complex mechanical equipment and answer difficult customer questions about product features. A Resident Service Engineer will perform start-up testing and deliver customer training on product capabilities, features, and general maintenance of the product. They will build and maintain a strong, trust-based customer relationship with their assigned customer(s) and will work closely with other supporting Packsize team members to provide exceptional customer service. What You’ll Do: Scheduling tasks at a customer’s job sites; troubleshooting issues quickly and effectively using technical drawings and documentation; working cross-functionally with R&D, Software, and Quality Engineering teams; performing routine maintenance and emergency services; analyzing customer KPIs to identify and resolve machine performance issues; continuously learning the customer’s operational processes, packaging designs, and technical specifications; installing Packsize solutions and training others to use and maintain them; handling basic clerical and administrative duties (emails, expense reports, travel arrangements, detailed technical reports); communicating productively with Packsize and customer personnel; adhering to all Packsize and customer safety protocols. Machine Operation: clearing jams, loading Z-fold, changing labels, changing bander paper, and adding glue to the machine. What You’ll Bring: customer service focus; knowledge of Windows platforms, hand tools, and mechanical platforms; ability to work independently with little supervision; basic Microsoft or Google Suite experience helpful; Associate’s Degree, Vocational Training, or equivalent experience (Bachelor’s preferred). Working Environment and Physical Demands: communicate effectively; work in production, warehouse, or manufacturing environments; move within confined spaces; stand for prolonged periods; work in noisy and variable temperatures; move up to 50 lbs; climb ladders or scaffolding; bend, stretch, push, pull, carry, and reach. Travel Requirements: all work performed at customer facilities; available on-call; overnight travel may be required for training; ability to travel domestically by vehicle or airplane.",
    store=True,
    #   summary="detailed",
    service_tier="default",
    text_format = json_formats.Resume,
    # text={
    #     "format": {
    #         "type": "json_schema",
    #         "name": "resume form",
    #         "schema": json_formats.Resume,
    #         "strict": True},
    # }
)
print(response.output_text)
resume_json = json.loads(response.output_text)


