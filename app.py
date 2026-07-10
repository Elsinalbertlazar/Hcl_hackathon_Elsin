import streamlit as st
from pathlib import Path

st.title("AML Month-End Dashboard Agent")

st.write("Download generated AML reports and dashboards.")

output_dir = Path("output")

files = [
    "january_2026_aml_money_laundering_dashboard.html",
    "anti_money_laundering_month_end_dashboard.html",
    "january_2026_consolidated_suspicious_activity.xlsx",
    "monthly_alerted_transactions.xlsx",
    "sar_usa_federal_gov_filing_template.docx",
]

for file_name in files:
    file_path = output_dir / file_name
    if file_path.exists():
        with open(file_path, "rb") as f:
            st.download_button(
                label=f"Download {file_name}",
                data=f,
                file_name=file_name,
            )
    else:
        st.warning(f"Missing: {file_name}")