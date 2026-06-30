import pandas as pd
import pymysql

print("Loading CSV...")

df = pd.read_csv("../data/final_cutoff.csv")
df = df.fillna(0)

print("CSV Loaded")
print("Total Rows:", len(df))

# ------------------------
# CONNECT MYSQL
# ------------------------

conn = pymysql.connect(
    host="127.0.0.1",
    user="root",
    password="goutham@23",
    database="eapcet2025",
    port=3306
)

cursor = conn.cursor()

print("Connected to MySQL")

# ------------------------
# INSERT COLLEGES
# ------------------------

print("Inserting colleges...")

college_sql = """
INSERT INTO colleges
(college_code, college_name, location, college_type, affiliated_to)
VALUES (%s,%s,%s,%s,%s)
"""

unique_colleges = df[
    [
        "college_code",
        "college_name",
        "location",
        "college_type",
        "affiliated_to"
    ]
].drop_duplicates()

for _, row in unique_colleges.iterrows():
    cursor.execute(
        college_sql,
        (
            row["college_code"],
            row["college_name"],
            row["location"],
            row["college_type"],
            row["affiliated_to"]
        )
    )

conn.commit()

print("Colleges inserted:", len(unique_colleges))

# ------------------------
# INSERT BRANCHES
# ------------------------

print("Inserting branches...")

branch_sql = """
INSERT INTO branches
(branch_code, branch_name)
VALUES (%s,%s)
"""

unique_branches = df[
    ["branch_code", "branch_name"]
].drop_duplicates()

for _, row in unique_branches.iterrows():
    cursor.execute(
        branch_sql,
        (
            row["branch_code"],
            row["branch_name"]
        )
    )

conn.commit()

print("Branches inserted:", len(unique_branches))

# ------------------------
# CREATE LOOKUPS
# ------------------------

cursor.execute("""
SELECT college_id, college_code
FROM colleges
""")

college_map = {
    code: cid
    for cid, code in cursor.fetchall()
}

cursor.execute("""
SELECT branch_id, branch_code
FROM branches
""")

branch_map = {
    code: bid
    for bid, code in cursor.fetchall()
}

# ------------------------
# INSERT CUTOFFS
# ------------------------

print("Inserting cutoffs...")

cutoff_sql = """
INSERT INTO cutoffs (
college_id,
branch_id,
oc_boys,
oc_girls,
bc_a_boys,
bc_a_girls,
bc_b_boys,
bc_b_girls,
bc_c_boys,
bc_c_girls,
bc_d_boys,
bc_d_girls,
bc_e_boys,
bc_e_girls,
sc_i_boys,
sc_i_girls,
sc_ii_boys,
sc_ii_girls,
sc_iii_boys,
sc_iii_girls,
st_boys,
st_girls,
ews_boys,
ews_girls
)
VALUES (
%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,
%s,%s,%s,%s,%s,%s,%s,%s,%s,%s,
%s,%s,%s,%s
)
"""

count = 0

for _, row in df.iterrows():

    college_id = college_map.get(
        row["college_code"]
    )

    branch_id = branch_map.get(
        row["branch_code"]
    )

    cursor.execute(
        cutoff_sql,
        (
            college_id,
            branch_id,

            row["oc_boys"],
            row["oc_girls"],

            row["bc_a_boys"],
            row["bc_a_girls"],

            row["bc_b_boys"],
            row["bc_b_girls"],

            row["bc_c_boys"],
            row["bc_c_girls"],

            row["bc_d_boys"],
            row["bc_d_girls"],

            row["bc_e_boys"],
            row["bc_e_girls"],

            row["sc_i_boys"],
            row["sc_i_girls"],

            row["sc_ii_boys"],
            row["sc_ii_girls"],

            row["sc_iii_boys"],
            row["sc_iii_girls"],

            row["st_boys"],
            row["st_girls"],

            row["ews_boys"],
            row["ews_girls"]
        )
    )

    count += 1

conn.commit()

print("Cutoffs inserted:", count)

cursor.close()
conn.close()

print("DONE SUCCESSFULLY")