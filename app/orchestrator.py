from app.ingestion.load_data import load_csv
from app.profiling.profiler import profile_data
from app.eda.basic_eda import basic_eda
from app.eda.advanced_eda import advanced_eda
from app.eda.plots import generate_plots
from app.decision_engine.engine import decide_actions

from app.llm.runner import run_llm_analysis

from app.reports.generate_html import generate_html
from app.reports.generate_pdf import generate_pdf


def run_pipeline(csv_path: str):
    print(">>> PIPELINE STARTED")

    # 1️⃣ Load CSV
    df = load_csv(csv_path)
    print(">>> CSV LOADED")

    # 2️⃣ Profile data (metadata only, no heavy compute)
    profile = profile_data(df)
    print(">>> DATA PROFILED")

    # 3️⃣ Decide pipeline behavior (LLM on/off, rules)
    decisions = decide_actions(profile)
    print(f">>> DECISIONS: {decisions}")

    # 4️⃣ Basic EDA (shape, dtypes, missing, duplicates)
    basic = basic_eda(df)
    print(">>> BASIC EDA COMPLETE")

    # 5️⃣ Advanced EDA (skewness, kurtosis, variance, outliers)
    advanced = advanced_eda(df)
    print(">>> ADVANCED EDA COMPLETE")

    # 6️⃣ Generate EDA plots (histograms, boxplots, heatmap)
    print(">>> GENERATING EDA PLOTS")
    plot_paths = generate_plots(df)

    # 7️⃣ LLM analysis (OPTIONAL, SAFE)
    llm_text = "LLM analysis skipped."

    if decisions.get("use_llm", False):
        try:
            print(">>> RUNNING LLM ANALYSIS")
            llm_text = run_llm_analysis(basic, advanced)
            print(">>> LLM ANALYSIS COMPLETE")
        except Exception as e:
            llm_text = f"LLM failed safely: {e}"
            print(">>> LLM FAILED, CONTINUING WITHOUT IT")

    # 8️⃣ Generate HTML report
    print(">>> GENERATING HTML REPORT")
    html_path = generate_html(
        basic=basic,
        advanced=advanced,
        llm_text=llm_text,
        plot_paths=plot_paths
    )

    # 9️⃣ Generate PDF report
    print(">>> GENERATING PDF REPORT")
    generate_pdf(html_path, "output/reports/eda_report.pdf")

    print(">>> PIPELINE FINISHED SUCCESSFULLY")
