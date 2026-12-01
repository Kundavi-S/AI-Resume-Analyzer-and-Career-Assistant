from core.llm import get_llm
from core.prompts import EVALUATION_PROMPT

def evaluate_analysis(resume_text, analysis):
    llm = get_llm()

    prompt = EVALUATION_PROMPT.format(
        resume_text=resume_text,
        analysis=analysis
    )

    response = llm.invoke(prompt)
    return response.content