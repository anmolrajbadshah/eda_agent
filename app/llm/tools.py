from langchain.tools import tool


@tool
def basic_summary(summary: str) -> str:
    """
    Receives a text summary of basic EDA results and
    makes it available to the agent for reasoning.
    """
    return summary


@tool
def advanced_summary(summary: str) -> str:
    """
    Receives a text summary of advanced EDA statistics
    such as skewness and outliers.
    """
    return summary
