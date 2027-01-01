
// Get Item ID from URL
let params = new URLSearchParams(window.location.search);

let itemId = params.get("item_id") || params.get("id");

// Display Item ID
document.getElementById("item_id").value = itemId || "";


// Submit Claim Form
document.getElementById("claimForm").addEventListener("submit", function(event) {

    event.preventDefault();

    let secretAnswer = document.getElementById("secret_answer").value.trim();

    let description = document.getElementById("claim_description").value.trim();

    let message = document.getElementById("message");

    if (!itemId) {
        message.innerText = "Item ID is missing!";
        return;
    }

    if (secretAnswer === "") {
        message.style.color = "red";
        message.innerText = "Please enter secret answer.";
        return;
    }

    if (description === "") {
        message.style.color = "red";
        message.innerText = "Please enter claim description.";
        return;
    }


    // Send Claim to Flask Backend
    fetch("http://127.0.0.1:5000/api/claim", {

        method: "POST",

        credentials: "include",

        headers: {
            "Content-Type": "application/json"
        },

        body: JSON.stringify({
            item_id: itemId,
            secret_answer: secretAnswer,
            claim_description: description
        })

    })

    .then(function(response) {

        return response.json().then(function(data) {
            return {
                status: response.status,
                data: data
            };
        });

    })

    .then(function(result) {

        if (result.status == 200) {

            message.style.color = "green";

            message.innerText =
                result.data.message +
                ". Your Claim ID is: " +
                result.data.claim_id;

            document.getElementById("claimForm").reset();
            document.getElementById("item_id").value = itemId;

        }
        else {

            message.style.color = "red";
            message.innerText = result.data.message;

        }

    })

    .catch(function(error) {

        console.log("Claim Error:", error);

        message.style.color = "red";
        message.innerText = "Unable to connect to server.";

    });

});
