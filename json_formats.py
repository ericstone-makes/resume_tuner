from pydantic import BaseModel

class JobBullet(BaseModel):
    bullet_text: str

class Job(BaseModel):
    title: str
    company: str
    location: str
    start_date: str
    end_date:str
    bullets: list[JobBullet]

class Skill(BaseModel):
    skill: str

class SkillFamily(BaseModel):
    family_name: str
    family: list[Skill]

class Resume(BaseModel):
    skills: list[SkillFamily]
    jobs: list[Job]