from flask import Flask,request,jsonify
from flask_cors import CORS
import pymysql


app = Flask(__name__)

CORS(app)



# MYSQL CONNECTION

def get_connection():

    return pymysql.connect(

        host="localhost",

        user="root",

        password="goutham@23",

        database="eapcet2025",

        cursorclass=pymysql.cursors.DictCursor

    )





# HOME TEST

@app.route("/")

def home():

    return "TG EAPCET API Running"






# GET BRANCHES

@app.route("/branches")

def branches():


    conn=get_connection()

    cursor=conn.cursor()


    cursor.execute(

        """

        SELECT branch_id,branch_name

        FROM branches

        """

    )


    data=cursor.fetchall()


    conn.close()


    return jsonify(data)









# PREDICT API


@app.route("/predict",methods=["POST"])

def predict():


    try:


        data=request.json


        print("POST DATA:",data)



        branch=data.get("branch")

        rank=int(data.get("rank"))


        category=data.get("category")

        gender=data.get("gender")





        if not branch or not rank:


            return jsonify({

                "error":"Missing data"

            }),400






        # cutoff column mapping


        cutoff_column = category.lower()+"_"+gender.lower()





        conn=get_connection()

        cursor=conn.cursor()





        query=f"""

        SELECT

        c.college_name,

        b.branch_name,

        cu.{cutoff_column} AS cutoff


        FROM cutoffs cu


        JOIN colleges c

        ON cu.college_id=c.college_id



        JOIN branches b

        ON cu.branch_id=b.branch_id




        WHERE

        cu.branch_id=%s

        AND cu.{cutoff_column} >= %s



        ORDER BY cutoff ASC



        LIMIT 20


        """





        cursor.execute(

            query,

            (

            branch,

            rank

            )

        )





        rows=cursor.fetchall()



        results=[]



        for row in rows:



            results.append({



                "college_name":

                row["college_name"]

                .replace("\r\n"," ")

                .strip(),




                "branch_name":

                row["branch_name"]

                .replace("\r\n"," ")

                .strip(),




                "cutoff":

                row["cutoff"]



            })







        conn.close()



        return jsonify(results)






    except Exception as e:



        print(e)


        return jsonify({

            "error":str(e)

        }),500





if __name__ == "__main__":
    app.run()