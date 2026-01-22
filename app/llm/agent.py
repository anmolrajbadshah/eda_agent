from langchain.agents import initialize_agent, AgentType
from app.llm.llm_client import get_llm
from app.llm.tools import basic_summary, advanced_summary


def create_agent():
    llm = get_llm()
    tools = [basic_summary, advanced_summary]

    agent = initialize_agent(
        tools=tools,
        llm=llm,
        agent=AgentType.ZERO_SHOT_REACT_DESCRIPTION,
        verbose=True
    )

    return agent
