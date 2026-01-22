import os
from jinja2 import Environment, FileSystemLoader
from app.utils.helpers import ensure_dir


def generate_html(basic, advanced, llm_text, plot_paths):
    ensure_dir("output/reports")

    # Convert plot paths to absolute paths (CRITICAL)
    abs_plot_paths = [os.path.abspath(p) for p in plot_paths]

    env = Environment(loader=FileSystemLoader("app/reports/templates"))
    template = env.get_template("report.html")

    html = template.render(
        basic=basic,
        advanced=advanced,
        llm_text=llm_text,
        plots=abs_plot_paths
    )

    path = "output/reports/eda_report.html"
    with open(path, "w", encoding="utf-8") as f:
        f.write(html)

    return path
