import tabula
import pandas as pd
import glob


pdf_files = glob.glob("../pdf/*.pdf")


print("PDF found:")
print(pdf_files)


pdf_path = pdf_files[0]


tables = tabula.read_pdf(
    pdf_path,
    pages="all",
    multiple_tables=True
)


data = pd.concat(tables)


data.to_csv(
    "../data/cutoff.csv",
    index=False
)


print("PDF converted successfully")