import streamlit as st
from csv_profiler.profiling import profile_rows
from csv_profiler.render import render_markdown
import csv
from io import StringIO # wrap text into a file-like object
import json
from pathlib import Path


st.set_page_config(page_title="CSV Profiler", layout="wide")
st.title("CSV Profiler - Rashed")
st.caption("Week 01 • Day 04 — Streamlit GUI")

st.sidebar.header("Inputs")
source = st.sidebar.selectbox("Data source", ["Upload", "Local path"])
st.write("Selected:", source)


if "report" not in st.session_state:
    st.session_state.report = None

show_preview = st.checkbox("Show preview", value=True)
uploaded_file = st.file_uploader("Upload your CSV file", type=["csv"])

if uploaded_file is None:
    st.write("### Please upload a CSV file to generate the report :)")

if uploaded_file is not None and show_preview:
    text = uploaded_file.getvalue().decode("utf-8-sig") # change bytes to str
    file_like = StringIO(text) # wrap str into a file-like object
    reader = csv.DictReader(file_like) # read the data from a file (eg. CSV) and present it as a sequence of dictionaries (rows)
    rows = list(reader) # convert reader to a list of rows

    st.write("Data Preview:")
    st.write(rows[:5])  
    profile_result = profile_rows(rows)
    st.session_state.report = profile_result
    if st.session_state.report is not None:
        n_rows = st.session_state.report["n_rows"]
        n_cols = st.session_state.report["n_cols"]
        cols = st.columns(2)
        cols[0].metric("Rows", n_rows)
        cols[1].metric("Columns", n_cols)
        if st.button("generate report"):
            st.write("Column Profiles:")
            st.write(st.session_state.report["columns"])
            st.markdown(render_markdown(st.session_state.report))
            md_text = render_markdown(st.session_state.report)
            json_text = json.dumps(st.session_state.report, indent=2, ensure_ascii=False)
            st.download_button("Get JSON", data=json_text, file_name="report.json")
            st.download_button("Get Markdown", data=md_text, file_name="report.md")
            output_dir = Path("outputs")
            output_dir.mkdir(parents=True, exist_ok=True)
            (output_dir / "report.json").write_text(json_text, encoding="utf-8")
            (output_dir / "report.md").write_text(md_text, encoding="utf-8")
            st.success("Reports saved to local directory!")

        









