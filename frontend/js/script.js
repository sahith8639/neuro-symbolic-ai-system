const API="http://127.0.0.1:5000"


function addRule(){

let condition=document.getElementById("condition").value
let result=document.getElementById("result").value

fetch(API+"/add_rule",{
method:"POST",
headers:{
"Content-Type":"application/json"
},
body:JSON.stringify({
condition:condition,
result:result
})
})
.then(res=>res.json())
.then(data=>{
alert(data.message)
})

}



function predict(){

let age=document.getElementById("age").value
let glucose=document.getElementById("glucose").value
let bp=document.getElementById("bp").value

fetch(API+"/predict",{
method:"POST",
headers:{
"Content-Type":"application/json"
},
body:JSON.stringify({
age:age,
glucose:glucose,
bp:bp
})
})
.then(res=>res.json())
.then(data=>{
document.getElementById("prediction").innerText =
"Prediction : "+data.prediction
})

}
function logout(){

localStorage.removeItem("loggedIn")

window.location.href="login.html"

}