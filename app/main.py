import typer
from app.orchestrator import run_pipeline

app = typer.Typer()

@app.command()
def analyze(csv: str):
    run_pipeline(csv)

if __name__ == "__main__":
    app()
