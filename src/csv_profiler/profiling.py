def basic_profile(rows: list[dict[str, str]]) -> dict:
    """Compute row count, column count, and missing values per column."""
    if not rows: # (row is empty)
        return {"row_count": 0, "column_count": 0, "missing_values": {}}

    row_count = len(rows) # count elemts of the list, each element is a row (dictionary)
    column_count = len(rows[0]) # check the first row (dictionary) and count its keys (columns)
    missing_values = {col: 0 for col in rows[0].keys()} # create a dictionary with column names as keys and 0 as initial count of missing values

    for row in rows:
        for col in missing_values:
            if row[col] == "":
                missing_values[col] += 1

    return {
        "row_count": row_count,
        "column_count": column_count,
        "missing_values": missing_values,
    }

# test the function

in_rows = [
   {"age": "19","city": "Riyadh"}, 
   {"age": "","city": "Jeddah"},
   {"age": "20","city": ""},
   {"age": "","city": ""},
]

profile_result = basic_profile(in_rows)
# print(profile_result)


# ---------------------------------------------

MISSING = {"", "na", "n/a", "null", "none", "nan"}

def is_missing(value: str | None) -> bool:
    if value is None:
        return True
    cleaned = value.strip().casefold()
    return cleaned in MISSING


def try_float(value: str) -> float | None:
    try:
        return float(value)
    except ValueError:
        return None
    

def infer_type(values: list[str]) -> str:
    usable = [v for v in values if not is_missing(v)]
    if not usable:
        return "text"
    for v in usable:
        if try_float(v) is None:
            return "text"
    return "number"

# test for (is_missing), (try_float) and (infer_type) are on the day2_exercise.ipynb

# ----------------------------------------------------------------

# My old implementation --> (it works well, but i have to use the baseline in slides to build another functions on it.)


# def profile_rows(rows: list[dict[str, str]]) -> dict[int, int, list[str]]:
#     """returns number of rows, number of columns and list of column profiles"""
#     if not rows:
#         return {"row_count": 0, "column_count": 0, "col_profiles": []}

#     row_count = len(rows) # count of rows
#     column_count = len(rows[0]) # count of columns based on the first row
#     col_profiles = [] # initialize list of profiles

#     for col in rows[0].keys(): # for each column name in the first row
#         col_data = [row[col] for row in rows] # gather all data for that column across all rows
#         type = infer_type(col_data) # infer type
#         missing = sum(1 for v in col_data if is_missing(v)) # increse counter by 1 if there is a missing value
#         missing_percentage = missing / row_count # missing precentage
#         unique = len(set(col_data)) # set is unique :)

#         col_profiles.append({ # fill the profile dictionary
#             "name": col,
#             "type": type,
#             "missing": missing,
#             "missing_pct": missing_percentage,
#             "unique": unique
#         })
        
#     return {
#         "row_count": row_count,
#         "column_count": column_count,
#         "col_profiles": col_profiles
#     }




from collections import Counter

def profile_rows(rows: list[dict[str, str]]) -> dict:
    n_rows, columns = len(rows), list(rows[0].keys())
    col_profiles = []
    for col in columns:
        values = [r.get(col, "") for r in rows]
        usable = [v for v in values if not is_missing(v)]
        missing = len(values) - len(usable)
        inferred = infer_type(values)
        unique = len(set(usable))
        profile = {
            "name": col,
            "type": inferred,
            "missing": missing,
            "missing_pct": missing / n_rows if n_rows else 0.0,
            "unique": unique,
        }
        if inferred == "number":
            nums = [try_float(v) for v in usable]
            nums = [x for x in nums if x is not None]
            if nums:
                profile.update({"min": min(nums), "max": max(nums), "mean": sum(nums) / len(nums)})
        col_profiles.append(profile)
    return {"n_rows": n_rows, "n_cols": len(columns), "columns": col_profiles}



