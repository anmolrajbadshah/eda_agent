from langchain_community.llms import Ollama

def get_llm():
    return Ollama(
        model="mistral",
        base_url="http://host.docker.internal:11434",
        temperature=0.2
    )
