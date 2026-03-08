function login(){

let username = document.getElementById("username").value
let password = document.getElementById("password").value

/* Demo credentials */

if(username === "admin" && password === "admin123"){

localStorage.setItem("loggedIn","true")

window.location.href = "index.html"

}
else{

document.getElementById("loginError").innerText =
"Invalid username or password"

}

}