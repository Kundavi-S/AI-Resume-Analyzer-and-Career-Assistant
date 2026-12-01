from core.llm import get_llm
from core.prompts import JOB_MATCHING_PROMPT
from rag.rag_pipeline import ResumeRAG

def match_job(resume_text, job_description):
    rag = ResumeRAG(resume_text)

    context = rag.search(job_description, top_k=4)

    llm = get_llm()

    prompt = JOB_MATCHING_PROMPT.format(
        resume_text=context,
        job_description=job_description
    )

    response = llm.invoke(prompt)
    return response.content