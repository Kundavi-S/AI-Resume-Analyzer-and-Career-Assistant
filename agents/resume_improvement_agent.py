from core.llm import get_llm
from core.prompts import RESUME_IMPROVEMENT_PROMPT

def improve_resume(resume_text):
    llm = get_llm()

    prompt = RESUME_IMPROVEMENT_PROMPT.format(
        resume_text=resume_text
    )

    response = llm.invoke(prompt)
    return response.content