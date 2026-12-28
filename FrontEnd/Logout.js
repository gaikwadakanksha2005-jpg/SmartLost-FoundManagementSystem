
const LOGOUT_API_URL = "http://127.0.01:5000";
/* LOGOUT FUNCTION */

function logout() {

    fetch(`${LOGOUT_API_URL}/api/logout`, {

        method: "POST",
        credentials: "include"

    })

    .then(function(response) {

        if (!response.ok) {
            throw new Error("Logout failed.");
        }

        return response.json();

    })

    .then(function(data) {

        alert(data.message);

        window.location.href = "Login.html";

    })

    .catch(function(error) {

        console.log("Logout Error:", error);

        alert("Unable to logout. Please try again.");

    });

}
