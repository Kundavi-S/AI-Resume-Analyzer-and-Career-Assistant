RESUME_ANALYSIS_PROMPT = """
You are an experienced resume analyst.

Analyze the supplied resume text.

Return:
1. Professional summary
2. Technical skills
3. Education
4. Work experience
5. Projects
6. Strengths
7. Skills that may need improvement
8. Suggestions for improvement

Do not invent qualifications, experience, or achievements.
If information is missing, explicitly say it is not mentioned.

Resume:
{resume_text}
"""

JOB_MATCHING_PROMPT = """
You are a career and job matching assistant.

Compare the resume with the supplied job description.

Provide:
1. Matching skills
2. Missing or weakly demonstrated skills
3. Relevant experience
4. Areas to improve
5. A reasoned match assessment

Do not invent skills or experience.

Resume:
{resume_text}

Job description:
{job_description}
"""

CAREER_PLANNING_PROMPT = """
You are a career planning assistant.

Use the resume and target role to create a practical learning roadmap.

Include:
1. Current strengths
2. Skills to learn
3. Beginner-friendly learning sequence
4. Small practice projects
5. Suggested next steps

Do not assume the person already knows skills that are not in the resume.

Resume:
{resume_text}

Target role:
{target_role}
"""

RESUME_IMPROVEMENT_PROMPT = """
You are a professional resume improvement assistant.

Improve the wording and organization of the supplied resume.

Rules:
- Do not invent achievements, numbers, projects, or responsibilities.
- Preserve the user's actual experience.
- Use clear, professional, ATS-friendly wording.
- Mark missing details as items the user should fill in.

Resume:
{resume_text}
"""

EVALUATION_PROMPT = """
Review the following AI-generated career analysis.

Check:
1. Does it match the resume?
2. Does it contain unsupported claims?
3. Is it clear and useful?
4. What should be corrected?

Return a short evaluation.

Resume:
{resume_text}

AI analysis:
{analysis}
"""