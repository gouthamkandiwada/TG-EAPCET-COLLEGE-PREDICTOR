import { useEffect, useState } from "react";
import "./index.css";


function App() {


  const [branches, setBranches] = useState([]);

  const [branch, setBranch] = useState("");

  const [rank, setRank] = useState("");

  const [category, setCategory] = useState("oc");

  const [gender, setGender] = useState("boys");

  const [results, setResults] = useState([]);

  const [loading, setLoading] = useState(false);

  const [search, setSearch] = useState("");





  useEffect(() => {


    fetch("http://127.0.0.1:5000/branches")

      .then((response) => response.json())

      .then((data) => {

        setBranches(data);

      })

      .catch((error)=>{

        console.log(error);

      });



  }, []);








  const predictCollege = async () => {


    try {


      setLoading(true);


      const response = await fetch(

        "http://127.0.0.1:5000/predict",

        {


          method: "POST",


          headers: {


            "Content-Type": "application/json"


          },


          body: JSON.stringify({


            branch: branch,

            rank: rank,

            category: category,

            gender: gender


          })


        }


      );



      const data = await response.json();


      console.log(data);



      setResults(data);



      setLoading(false);



    }

    catch(error){


      console.log(error);


      setLoading(false);


    }


  };








  return (


    <div className="container">


      <h1>

        TG EAPCET COLLEGE PREDICTOR

      </h1>



      <p className="subtitle">

        Find colleges based on your EAPCET rank

      </p>





      <div className="box">



        <label>

          Select Branch

        </label>



        <select


          value={branch}


          onChange={(e)=>setBranch(e.target.value)}


        >



          <option value="">Select Branch</option>



          {

            branches.map((item)=>(


              <option

              key={item.branch_id}

              value={item.branch_id}

              >


                {item.branch_name}


              </option>



            ))


          }



        </select>








        <label>

          Enter Rank

        </label>


        <input


          type="number"


          value={rank}


          onChange={(e)=>setRank(e.target.value)}


        />








        <label>

          Category

        </label>


        <select


        value={category}


        onChange={(e)=>setCategory(e.target.value)}


        >


          <option value="oc">

          OC

          </option>


          <option value="bc_a">

          BC-A

          </option>


          <option value="bc_b">

          BC-B

          </option>


          <option value="bc_c">

          BC-C

          </option>


          <option value="bc_d">

          BC-D

          </option>


          <option value="bc_e">

          BC-E

          </option>


          <option value="sc_i">

          SC

          </option>


          <option value="st">

          ST

          </option>


          <option value="ews">

          EWS

          </option>


        </select>









        <label>

          Gender

        </label>



        <div className="gender">



          <button


          className={gender==="boys" ? "active" : ""}


          onClick={()=>setGender("boys")}


          >


            Male


          </button>






          <button


          className={gender==="girls" ? "active" : ""}


          onClick={()=>setGender("girls")}


          >


            Female


          </button>





        </div>







        <button


        className="predict"


        onClick={predictCollege}


        >


          Predict College


        </button>






      </div>










      <div className="results">



        <h2>

          Results ({results.length})


        </h2>





        <input


        className="search"


        placeholder="Search college..."


        value={search}


        onChange={(e)=>setSearch(e.target.value)}


        />







        {

          loading &&

          <h3>

          Searching colleges...

          </h3>


        }








        {


          results


          .filter((college)=>

            college.college_name

            .toLowerCase()

            .includes(search.toLowerCase())


          )


          .map((college,index)=>(



            <div


            className="card"


            key={index}


            >



              <h3>


                {college.college_name}


              </h3>



              <p>

              📚 Branch :

              {college.branch_name}


              </p>



              <p>

              🎯 Cutoff :

              {college.cutoff}


              </p>



              <span className="good">


                Good Chance


              </span>



            </div>



          ))


        }





      </div>





    </div>


  );


}



export default App;