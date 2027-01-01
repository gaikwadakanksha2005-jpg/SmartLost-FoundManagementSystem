
const API_URL = "http://127.0.0.1:5000";

let claimsContainer = document.getElementById("claimsContainer");


// FETCH MY CLAIMS
fetch(`${API_URL}/api/my-claims`, {

    method: "GET",
    credentials: "include"

})

.then(function(response) {

    if (response.status == 401) {

        claimsContainer.innerHTML =
            '<div class="no-claims">Login session not found. Please login again.</div>';

        throw new Error("Please login first");

    }

    if (!response.ok) {

        throw new Error("Unable to fetch claims");

    }

    return response.json();

})

.then(function(claims) {

    claimsContainer.innerHTML = "";

    // CHECK CLAIMS
    if (claims.length == 0) {

        claimsContainer.innerHTML =
            '<div class="no-claims">You have not submitted any claims yet.</div>';

        return;

    }

    // DISPLAY EACH CLAIM
    for (let i = 0; i < claims.length; i++) {

        let claim = claims[i];

        let card = document.createElement("div");

        card.className = "claim-card";


        // TOP SECTION
        let top = document.createElement("div");

        top.className = "claim-top";

        let claimId = document.createElement("p");

        claimId.innerText = "Claim ID: " + claim.claim_id;

        top.appendChild(claimId);


        // CLAIM STATUS
        let status = document.createElement("span");

        // GET ACTUAL CLAIM STATUS FROM DATABASE
        let claimStatus = (claim.claim_status || "pending").toLowerCase();

        status.className = "status";

        if (claimStatus == "pending") {
        status.classList.add("pending");
        }
        else if (claimStatus == "approved") {
            status.classList.add("approved");
        }
        else if (claimStatus == "rejected") {
            status.classList.add("rejected");
        }
        else if (claimStatus == "returned") {
            status.classList.add("returned");
        }
        status.innerText = claimStatus.toUpperCase();

        top.appendChild(status);

        card.appendChild(top);


        // ITEM IMAGE
        if (claim.image) {

            let img = document.createElement("img");

            img.className = "claim-img";

            img.src = "Images/Found/" + encodeURIComponent(claim.image);

            img.alt = claim.item_name || "Found Item";

            card.appendChild(img);

        }


        // ITEM NAME
        let heading = document.createElement("h3");

        heading.innerText = claim.item_name || "Item Name";

        card.appendChild(heading);


        // ITEM INFORMATION
        card.appendChild(createInfo("Item ID:", claim.item_id));

        card.appendChild(createInfo("Category:", claim.category));

        card.appendChild(createInfo("Location:", claim.location));

        card.appendChild(createInfo("Claim Description:", claim.claim_description));

        card.appendChild(createInfo("Claim Date:", formatDate(claim.claim_date)));


        // VIEW ITEM BUTTON
        let viewButton = document.createElement("a");

        viewButton.className = "view-btn";

        viewButton.innerText = "View Item Details";

        viewButton.href =
            "ItemDetail.html?id=" + claim.item_id + "&type=found";

        card.appendChild(viewButton);

        claimsContainer.appendChild(card);

    }

})

.catch(function(error) {

    console.log("My Claims Error:", error);

    if (error.message != "Please login first") {

        claimsContainer.innerHTML =
            '<div class="no-claims">Unable to load your claims. Please try again.</div>';

    }

});


// CREATE INFORMATION
function createInfo(label, value) {

    let p = document.createElement("p");

    p.className = "claim-info";

    let bold = document.createElement("b");

    bold.innerText = label + " ";

    p.appendChild(bold);

    p.appendChild(
        document.createTextNode(
            value == null || value === "" ? "Not available" : value
        )
    );

    return p;

}


// FORMAT DATE
function formatDate(dateString) {

    if (!dateString) {
        return "Not available";
    }

    let date = new Date(dateString);

    if (isNaN(date)) {
        return dateString;
    }

    let day = String(date.getDate()).padStart(2, "0");

    let month = String(date.getMonth() + 1).padStart(2, "0");

    let year = date.getFullYear();

    return day + "-" + month + "-" + year;

}


// LOGOUT FUNCTION
function logout() {

    fetch("http://127.0.0.1:5000/api/logout", {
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
        localStorage.removeItem("loggedInUser");
        alert("Logout successful");
        window.location.href = "Login.html";
    })

    .catch(function(error) {
        console.log("Logout Error:", error);
        alert("Unable to logout. Please try again.");
    });

}
