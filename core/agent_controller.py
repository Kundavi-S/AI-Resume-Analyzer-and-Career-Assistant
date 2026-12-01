from agents.resume_analysis_agent import analyze_resume
from agents.job_matching_agent import match_job
from agents.career_planning_agent import create_career_plan
from agents.resume_improvement_agent import improve_resume
from agents.evaluation_agent import evaluate_analysis


def execute_agent(task, resume_text, extra_input=""):

    if task == "Resume Analysis":
        result = analyze_resume(resume_text)

    elif task == "Job Matching":
        if not extra_input.strip():
            raise ValueError("Please enter a job description.")

        result = match_job(resume_text, extra_input)

    elif task == "Career Planning":
        if not extra_input.strip():
            raise ValueError("Please enter a target job role.")

        result = create_career_plan(resume_text, extra_input)

    elif task == "Resume Improvement":
        result = improve_resume(resume_text)

    elif task == "Evaluation":
        if not extra_input.strip():
            raise ValueError("Please provide an AI analysis to evaluate.")

        result = evaluate_analysis(resume_text, extra_input)

    else:
        raise ValueError("Unknown task selected.")

    return result