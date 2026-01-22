def decide_actions(profile):
    decisions = {
        "use_llm": True
    }

    if profile["rows"] > 1_000_000:
        decisions["use_llm"] = False

    return decisions
