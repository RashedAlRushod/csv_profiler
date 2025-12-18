# #----- YOU CAN NOT RUN THIS FILE HERE, YOU (MUST) USE COMMAND LINE "CLI" -----

# Day 3 - slide 64 (before update)

# from pathlib import Path
# import typer

# app = typer.Typer()

# @app.command(help="Profile a CSV file and write JSON + Markdown") # one command, so no need to mention function name in the CLI
# def profile(
#     input_path: Path = typer.Argument(..., help="Input CSV file"),
#     out_dir: Path = typer.Option(Path("outputs"), "--out-dir", help="Output folder"),
#     report_name: str = typer.Option("report", "--report-name", help="Base name for outputs"),
# ):
#     # implementation comes in hands-on
#     typer.echo(f"Input: {input_path}")
#     typer.echo(f"Out:   {out_dir}")
#     typer.echo(f"Name:  {report_name}")

# if __name__ == "__main__":
#     app()


# ----------------------------------------------------------------
# Day 3 - Task 5 slide 81

import json
import time
import typer
from pathlib import Path

from csv_profiler.io import read_csv_rows
from csv_profiler.profiling import profile_rows
from csv_profiler.render import render_markdown

app = typer.Typer()

@app.command(help="Profile a CSV file and write JSON + Markdown")
def profile(
    input_path: Path = typer.Argument(..., help="Input CSV file"),
    out_dir: Path = typer.Option(Path("outputs"), "--out-dir", help="Output folder"),
    report_name: str = typer.Option("report", "--report-name", help="Base name for outputs"),
    preview: bool = typer.Option(False, "--preview", help="Print a short summary"),
):
    

    start_time = time.time()

    rows = read_csv_rows(input_path)
    report = profile_rows(rows)

    out_dir.mkdir(parents=True, exist_ok=True) # create output directory if it doesn't exist

    json_path = out_dir / f"{report_name}.json"
    with json_path.open("w", encoding="utf-8") as json_file:
        json.dump(report, json_file, indent=4)

    md_path = out_dir / f"{report_name}.md"
    md_content = render_markdown(report)
    with md_path.open("w", encoding="utf-8") as md_file:
        md_file.write(md_content)

    end_time = time.time()
    duration = end_time - start_time
    print(f"Time taken: {duration:.2f} seconds")

    if preview:
        typer.echo(f"Profiled {report['n_rows']} rows and {report['n_cols']} columns in {duration:.2f} seconds.")
        typer.echo(f"JSON report written to: {json_path}")
        typer.echo(f"Markdown report written to: {md_path}")



if __name__ == "__main__":
    app()

# ----------------------------------------------------------------
# adding the timestamp to output directory (stritch) --> I have used ChatGPT for the strich :)

# import json
# import time
# from datetime import datetime
# from pathlib import Path

# import typer

# from csv_profiler.io import read_csv_rows
# from csv_profiler.profiling import profile_rows
# from csv_profiler.render import render_markdown

# app = typer.Typer()

# def default_out_dir() -> Path:
#     timestamp = datetime.now().strftime("%Y-%m-%d_%H%M")
#     return Path("outputs") / timestamp

# @app.command(help="Profile a CSV file and write JSON + Markdown")
# def profile(
#     input_path: Path = typer.Argument(..., help="Input CSV file"),
#     out_dir: Path = typer.Option(
#         None,
#         "--out-dir",
#         help="Output folder (defaults to outputs/<timestamp>/)",
#     ),
#     report_name: str = typer.Option("report", "--report-name", help="Base name for outputs"),
#     preview: bool = typer.Option(False, "--preview", help="Print a short summary"),
# ):
#     start_time = time.time()

#     if out_dir is None:
#         out_dir = default_out_dir()

#     rows = read_csv_rows(input_path)
#     report = profile_rows(rows)

#     out_dir.mkdir(parents=True, exist_ok=True)

#     json_path = out_dir / f"{report_name}.json"
#     with json_path.open("w", encoding="utf-8") as f:
#         json.dump(report, f, indent=4)

#     md_path = out_dir / f"{report_name}.md"
#     md_content = render_markdown(report)
#     with md_path.open("w", encoding="utf-8") as f:
#         f.write(md_content)

#     duration = time.time() - start_time
#     print(f"Time taken: {duration:.2f} seconds")

#     if preview:
#         typer.echo(f"Profiled {report['n_rows']} rows and {report['n_cols']} columns in {duration:.2f} seconds.")
#         typer.echo(f"JSON report written to: {json_path}")
#         typer.echo(f"Markdown report written to: {md_path}")

# if __name__ == "__main__":
#     app()
