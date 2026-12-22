
function loginStudent() {

    // Get values from form
    let email = document.getElementById("loginEmail").value;
    let password = document.getElementById("loginPass").value;
    let role = document.getElementById("loginRole").value;

    // Store values in object
    let student = {
        email: email,
        password: password,
        role: role
    };

    // Send data to Flask
    // fetch("http://127.0.0.1:5000/api/login", {
    fetch("http://10.98.223.129:5000/api/login", {
        method: "POST",
        credentials: "include",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(student)
    })

    .then(function(response) {
        return response.json();
    })

    .then(function(data) {

        if (data.message != "Login successful") {
            alert(data.message);
            return;
        }

        alert(data.message);

        localStorage.setItem(
            "loggedInUser",
            JSON.stringify(data.user)
        );

        if (data.user.role.toLowerCase() == "admin") {
            window.location.href = "Admin.html";
        }
        else {
            window.location.href = "Dashboard.html";
        }

    })

    .catch(function(error) {
        alert("Server connection failed. Please start Flask server.");
        console.log(error);
    });
}
