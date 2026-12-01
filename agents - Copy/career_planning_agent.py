from core.llm import get_llm
from core.prompts import CAREER_PLANNING_PROMPT

def create_career_plan(resume_text, target_role):
    llm = get_llm()

    prompt = CAREER_PLANNING_PROMPT.format(
        resume_text=resume_text,
        target_role=target_role
    )

    response = llm.invoke(prompt)
    return response.content