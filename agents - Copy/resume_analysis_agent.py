from core.llm import get_llm
from core.prompts import RESUME_ANALYSIS_PROMPT
from rag.rag_pipeline import ResumeRAG

def analyze_resume(resume_text):
    rag = ResumeRAG(resume_text)

    relevant_context = rag.search(
        "skills education work experience projects qualifications"
    )

    llm = get_llm()

    prompt = RESUME_ANALYSIS_PROMPT.format(
        resume_text=relevant_context
    )

    response = llm.invoke(prompt)
    return response.content