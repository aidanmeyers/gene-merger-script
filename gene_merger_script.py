import pandas as pd

def load_spreadsheet(file_path, sheet_num):
    df = pd.read_excel(file_path)
    df["Source"] = sheet_num
    return df

# File paths
files = [
    (r"file\name1.xlsx", 1),
    (r"file\name2.xlsx", 2),
    (r"file\name3.xlsx", 3),
]

# Load all files
combined_df = pd.concat(
    [load_spreadsheet(path, num) for path, num in files],
    ignore_index=True
)

# Group by gene
grouped = combined_df.groupby("Gene Name").agg({
    "Gene ID": "first",
    "Sequence": lambda x: ", ".join(pd.unique(x.astype(str))),
    "Mutations": lambda x: ", ".join(pd.unique(x.astype(str))),
    "Source": lambda x: ", ".join(
        map(str, sorted(pd.unique(x)))
    )
}).reset_index()

# Count appearances
counts = combined_df.groupby("Gene Name").size()

grouped["Total Occurrences"] = grouped["Gene Name"].map(
    lambda g: f"{counts[g]} Occurrences"
)

# Only keep genes present in more than one spreadsheet
grouped = grouped[
    grouped["Gene Name"].map(counts) > 1
]

# Save output
output_path = r"output\CommonGenes.xlsx"
grouped.to_excel(output_path, index=False)

print(f"Saved to {output_path}")
