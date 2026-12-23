
function togglePass(id, btn) {
    let input = document.getElementById(id);

    if (input.type == "password") {
        input.type = "text";
        btn.textContent = "Hide";
    }
    else {
        input.type = "password";
        btn.textContent = "👁️";
    }
}


function registerStudent() {

    let name = document.getElementById("fullName").value.trim();
    let email = document.getElementById("regEmail").value.trim();
    let phone = document.getElementById("phone").value;
    let password = document.getElementById("pass1").value;
    let confirmPassword = document.getElementById("pass2").value;
    let studentClass = document.getElementById("studentClass").value;
    let division = document.getElementById("division").value;
    let rollNumber = document.getElementById("rollNumber").value;

    if (password != confirmPassword) {
        alert("Passwords do not match!");
        return;
    }

    let student = {
        name: name,
        email: email,
        password: password,
        phone: phone,
        class: studentClass,
        division: division,
        rno: rollNumber
    };

    fetch("http://10.98.223.129:5000/api/register", {
        method: "POST",
        headers: {
            "Content-Type": "application/json"
        },
        body: JSON.stringify(student)
    })
    .then(response => response.json())
    .then(data => {

        alert(data.message);

        if (data.message == "Student registered successfully") {
            window.location.href = "Login.html";
        }

    })
    .catch(error => {
        alert("Server connection failed!");
        console.log(error);
    });
}
