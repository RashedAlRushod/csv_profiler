from __future__ import annotations
from pathlib import Path
import json

def write_json(report: dict, path: str | Path) -> None:
    """Write a dictionary report as a JSON"""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True) # 'parents=True' creates missing parent, 'exist_ok=True' avoids error if directory already exists 
    with path.open("w", encoding="utf-8") as file:
        json.dump(report, file, indent=4) #'indent=4' for readability.


# Generated data using GenAI
data_to_save = {
    "summary": "Data Profile Report",
    "row_count": 500,
    "columns": {
        "id": {"missing": 0, "type": "int"},
        "name": {"missing": 15, "type": "string"}
    }
}

# (I stopped these since i dont want them now) 
# output_directory = r"C:\Users\rashe\sdaia_bootcamp\csv_profiler\outputs"
# filename = "profile_summary.json"
# full_output_path = Path(output_directory) / filename # cmobine paths

# write_json(data_to_save, full_output_path)

# ---------------------------------------------------------------------------

def write_markdown(report: dict, path: str | Path) -> None:
    """ - """
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    with path.open("w", encoding="utf-8") as file:
        file.write("# Data Profile Report\n\n")
        file.write(f"**Row Count:** {report['row_count']}\n\n")
        file.write(f"**Column Count:** {report['column_count']}\n\n")
        file.write("## Missing Values per Column\n\n")
        for col, missing in report["missing_values"].items():
            file.write(f"- **{col}**: {missing} missing values\n")



# generated data using GenAI
sample_report = {
    "row_count": 100,
    "column_count": 5,
    "missing_values": {
        "Name": 0,
        "Age": 12,
        "Email": 5,
        "State": 30,
        "Zip": 0
    }
}

# (I stopped these since i dont want them now)
# output_path = r"C:\Users\rashe\sdaia_bootcamp\csv_profiler\outputs\report.md"
# write_markdown(sample_report, output_path)


#--------------------------------------------------------------------------

# i have implements this function using w1_d3.ipynb file and test it there :)
from datetime import datetime

def render_markdown(report: dict) -> str:
    lines: list[str] = []

    lines.append(f"# CSV Profiling Report\n")
    lines.append(f"Generated: {datetime.now().isoformat(timespec='seconds')}\n")

    lines.append("## Summary\n")
    lines.append(f"- Rows: **{report['n_rows']}**")
    lines.append(f"- Columns: **{report['n_cols']}**\n")

    lines.append("## Columns\n")
    lines.append("| name | type | missing | missing_pct | unique |")
    lines.append("|---|---:|---:|---:|---:|")
    for col in report["columns"]:
        lines.append(f"| {col['name']} | {col['type']} | {col['missing']} | {col['missing_pct']:.2%} | {col['unique']} |")
    lines.append("\n## Notes\n")
    lines.append("- Missing values are: `''`, `na`, `n/a`, `null`, `none`, `nan` (case-insensitive)")

    return "\n".join(lines)






































