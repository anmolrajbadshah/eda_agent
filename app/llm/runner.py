from app.llm.llm_client import get_llm


def run_llm_analysis(basic, advanced):
    llm = get_llm()

    prompt = f"""
You are a senior data analyst.

Below is exploratory data analysis output.

BASIC EDA:
{basic}

ADVANCED EDA:
{advanced}

Your tasks:
1. Summarize key insights
2. Identify data quality risks
3. Suggest next analytical steps

Do not invent numbers.
Be concise and professional.
"""

    # ✅ Correct modern LangChain call
    response = llm.invoke(prompt)

    return response
