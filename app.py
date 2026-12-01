import asyncio
import streamlit as st

from config import validate_config
from services.pdf_service import extract_text_from_pdf
from services.resume_service import (
    save_analysis,
    get_analysis_history
)
from services.report_service import create_pdf_report

from core.agent_controller import execute_agent
from core.react_executor import run_react


st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="📄",
    layout="wide"
)

st.title("AI Resume Analyzer & Career Assistant")

st.write(
    "Upload your resume to analyze your skills, "
    "explore job opportunities and plan your career."
)

try:
    validate_config()
except ValueError as error:
    st.error(str(error))
    st.stop()


if "resume_text" not in st.session_state:
    st.session_state.resume_text = ""

if "analysis_result" not in st.session_state:
    st.session_state.analysis_result = ""


st.sidebar.title("Navigation")

page = st.sidebar.radio(
    "Choose a feature",
    [
        "Resume Analysis",
        "Job Matching",
        "Career Planning",
        "Resume Improvement",
        "Ask AI Assistant",
        "Analysis History"
    ]
)


st.sidebar.divider()

uploaded_file = st.sidebar.file_uploader(
    "Upload your resume (PDF)",
    type=["pdf"]
)


if uploaded_file is not None:
    if st.sidebar.button("Process Resume"):
        try:
            with st.spinner("Reading your resume..."):
                pdf_bytes = uploaded_file.getvalue()

                import fitz

                document = fitz.open(
                    stream=pdf_bytes,
                    filetype="pdf"
                )

                text = "\n".join(
                    page.get_text("text")
                    for page in document
                )

                document.close()

                if not text.strip():
                    st.sidebar.error(
                        "No readable text found in this PDF."
                    )
                else:
                    st.session_state.resume_text = text
                    st.sidebar.success("Resume processed!")

        except Exception as error:
            st.sidebar.error(f"PDF error: {error}")


resume_text = st.session_state.resume_text


if resume_text:
    st.sidebar.success("Resume is ready")
    st.sidebar.caption(
        f"Resume words: {len(resume_text.split())}"
    )
else:
    st.info("Upload and process a PDF resume using the sidebar.")


def display_result(task, result):
    st.session_state.analysis_result = result
    save_analysis(task, result)

    st.subheader("Analysis Result")
    st.markdown(result)


def run_selected_agent(task, extra_input=""):
    if not resume_text:
        st.warning("Please upload and process a resume first.")
        return

    try:
        with st.spinner("AI is working..."):
            result = execute_agent(
                task,
                resume_text,
                extra_input
            )

        display_result(task, result)

    except Exception as error:
        st.error(f"An error occurred: {error}")


if page == "Resume Analysis":

    st.header("Resume Analysis")

    if st.button("Analyze My Resume"):
        run_selected_agent("Resume Analysis")


elif page == "Job Matching":

    st.header("Job Matching")

    job_description = st.text_area(
        "Paste the job description",
        height=200
    )

    if st.button("Match My Resume"):
        run_selected_agent(
            "Job Matching",
            job_description
        )


elif page == "Career Planning":

    st.header("Career Planning")

    target_role = st.text_input(
        "Enter your target job role",
        placeholder="Example: Machine Learning Engineer"
    )

    if st.button("Create Career Plan"):
        run_selected_agent(
            "Career Planning",
            target_role
        )


elif page == "Resume Improvement":

    st.header("Resume Improvement")

    st.write(
        "Get suggestions to improve your resume "
        "without inventing experience or achievements."
    )

    if st.button("Improve My Resume"):
        run_selected_agent("Resume Improvement")


elif page == "Ask AI Assistant":

    st.header("Ask AI Assistant")

    question = st.text_input(
        "Ask something about your resume",
        placeholder="Example: What technical skills are mentioned?"
    )

    if st.button("Ask"):
        if not resume_text:
            st.warning("Please upload a resume first.")

        elif not question.strip():
            st.warning("Please enter a question.")

        else:
            try:
                with st.spinner("Selecting and calling an MCP tool..."):
                    answer = asyncio.run(
                        run_react(resume_text, question)
                    )

                display_result("MCP Assistant", answer)

            except Exception as error:
                st.error(
                    "MCP request failed. Make sure the MCP "
                    f"server is running. Details: {error}"
                )


elif page == "Analysis History":

    st.header("Analysis History")

    history = get_analysis_history()

    if not history:
        st.info("No analysis history is available.")

    else:
        for item in reversed(history):
            with st.expander(
                f"{item['task']} — {item['created_at']}"
            ):
                st.markdown(item["result"])


if st.session_state.analysis_result:

    st.divider()

    if st.button("Generate PDF Report"):
        try:
            report_path = create_pdf_report(
                "AI Resume Analysis Report",
                st.session_state.analysis_result
            )

            with open(report_path, "rb") as report:
                st.download_button(
                    "Download Report",
                    data=report,
                    file_name="career_analysis_report.pdf",
                    mime="application/pdf"
                )

        except Exception as error:
            st.error(f"Report generation failed: {error}")