from crewai import Crew, Process
from crewai_practice.agents import doc_researcher,web_researcher#, writer#, question_validator
from crewai_practice.tasks import search_doc_task, search_web_task#, write_task#, validation_task

def run_crew(question: str) -> str:
    crew = Crew(
        agents=[doc_researcher, web_researcher],
        tasks=[search_doc_task, search_web_task],
        process=Process.sequential,  # 質問判定→検索→回答の順
        verbose=False,
    )

    result = crew.kickoff(inputs={"question": question})
    return str(result)