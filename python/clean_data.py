import pandas as pd


# File paths

input_file = "../data/cutoff.csv"

output_file = "../data/final_cutoff.csv"



# Read CSV file

df = pd.read_csv(input_file)


print("Before Cleaning:")
print(df.shape)



# Remove completely empty rows

df.dropna(
    how="all",
    inplace=True
)



# Remove completely empty columns

df.dropna(
    axis=1,
    how="all",
    inplace=True
)



# Remove columns created by PDF extraction

df = df.loc[
    :,
    ~df.columns.str.contains("^Unnamed")
]



# Rename columns

df.rename(

    columns={


        "Inst\rCode":
        "college_code",


        "Institute Name":
        "college_name",


        "Place":
        "location",


        "College\rType":
        "college_type",


        "Affiliated To":
        "affiliated_to",


        "Branch\rCode":
        "branch_code",


        "Branch Name":
        "branch_name",



        "OC\rBOYS":
        "oc_boys",

        "OC\rGIRLS":
        "oc_girls",



        "BC_A\rBOYS":
        "bc_a_boys",

        "BC_A\rGIRLS":
        "bc_a_girls",



        "BC_B\rBOYS":
        "bc_b_boys",

        "BC_B\rGIRLS":
        "bc_b_girls",



        "BC_C\rBOYS":
        "bc_c_boys",

        "BC_C\rGIRLS":
        "bc_c_girls",



        "BC_D\rBOYS":
        "bc_d_boys",

        "BC_D\rGIRLS":
        "bc_d_girls",



        "BC_E\rBOYS":
        "bc_e_boys",

        "BC_E\rGIRLS":
        "bc_e_girls",



        "SC_I\rBOYS":
        "sc_i_boys",

        "SC_I\rGIRLS":
        "sc_i_girls",



        "SC_II\rBOYS":
        "sc_ii_boys",

        "SC_II\rGIRLS":
        "sc_ii_girls",



        "SC_III\rBOYS":
        "sc_iii_boys",

        "SC_III\rGIRLS":
        "sc_iii_girls",



        "ST\rBOYS":
        "st_boys",

        "ST\rGIRLS":
        "st_girls",



        "EWS\rBOYS":
        "ews_boys",

        "EWS\rGIRLS":
        "ews_girls"

    },


    inplace=True

)



# Remove unnecessary columns

remove_columns = [

    "Dist\rCode",

    "Co\rEducatio\rn",

    "Co"

]


df.drop(

    columns=remove_columns,

    errors="ignore",

    inplace=True

)



# Save final database-ready CSV

df.to_csv(

    output_file,

    index=False

)



print("\nCleaning completed successfully")


print("\nFinal Columns:")

print(df.columns)



print("\nTotal Records:")

print(len(df))

