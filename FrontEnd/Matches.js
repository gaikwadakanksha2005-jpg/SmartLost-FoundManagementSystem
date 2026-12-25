
const API_URL = "http://127.0.0.1:5000";

document.addEventListener("DOMContentLoaded", function () {
    loadMatches();
});


// DISPLAY NAVBAR ACCORDING TO ROLE
function displayNavbar(role) {

    const navbar = document.getElementById("navbar");

    if (role === "admin") {

        navbar.innerHTML = `
            <a href="Admin.html">Dashboard</a>
            <a href="Admin.html#reportsSection">Reports</a>
            <a href="Matches.html" class="active">Matches</a>
            <a href="Notifications.html">🔔 Notifications</a>
            <a href="Login.html" class="logout-link">Logout</a>
        `;

        document.getElementById("pageTitle").innerText =
            "Admin - Matches";

        document.getElementById("pageDescription").innerText =
            "View and manage all lost and found item matches";

    } else {

        navbar.innerHTML = `
            <a href="Home.html">Home</a>
            <a href="Dashboard.html">Dashboard</a>
            <a href="LostItems.html">Lost Items</a>
            <a href="FoundItems.html">Found Items</a>
            <a href="Notifications.html">🔔 Notifications</a>
            <a href="#" class="logout-link"
               onclick="logout(); return false;">Logout</a>
        `;

        document.getElementById("pageTitle").innerText =
            "Matches & Notifications";

        document.getElementById("pageDescription").innerText =
            "Found items that match your lost item reports";
    }
}


// LOAD MATCHES
async function loadMatches() {

    const container = document.getElementById("matchesContainer");
    const message = document.getElementById("matchMessage");

    let role = "";

    try {

        let response = await fetch(
            `${API_URL}/api/admin/matches`,
            { credentials: "include" }
        );

        if (response.status === 403) {

            response = await fetch(
                `${API_URL}/api/student/matches`,
                { credentials: "include" }
            );

            role = "student";

        } else {
            role = "admin";
        }

        displayNavbar(role);

        if (!response.ok) {
            message.innerText =
                "Unable to load matches. Please login again.";
            return;
        }

        const matches = await response.json();

        container.innerHTML = "";
        message.innerText = "";

        if (matches.length === 0) {
            message.innerText = "No matches found.";
            return;
        }


        // TOTAL MATCHES
        const count = document.createElement("h3");

        count.className = "match-count";
        count.innerText = "Total Matches: " + matches.length;

        container.appendChild(count);


        // DISPLAY MATCH CARDS
        matches.forEach(function (match) {

            const card = document.createElement("div");
            card.className = "match-card";


            // STATUS
            const status = document.createElement("span");

            status.className = "match-badge";
            status.innerText = match.match_status;


            // HEADING
            const heading = document.createElement("h3");

            heading.innerText =
                "Matching Item: " + match.lost_item_name;


            // LOST ITEM DETAILS
            const lostTitle = document.createElement("h4");

            lostTitle.innerText = "Lost Item Details";

            const lostDetails = document.createElement("p");

            lostDetails.innerText =
                "Item Name: " + match.lost_item_name +
                "\nCategory: " + match.lost_category +
                "\nLocation: " + match.lost_location +
                "\nReported By: " + match.lost_student_name;


            // FOUND ITEM DETAILS
            const foundTitle = document.createElement("h4");

            foundTitle.innerText = "Found Item Details";

            const foundDetails = document.createElement("p");

            foundDetails.innerText =
                "Item Name: " + match.found_item_name +
                "\nCategory: " + match.found_category +
                "\nLocation: " + match.found_location +
                "\nReported By: " + match.found_student_name;


            // MATCH INFORMATION
            const details = document.createElement("p");

            details.innerText =
                "Matched On: Category and Location";


            // ACTION BUTTONS
            const actions = document.createElement("div");

            actions.className = "actions";


            // VIEW BUTTON
            const viewButton = document.createElement("button");

            viewButton.className = "green-btn";
            viewButton.innerText = "View Matched Item →";

            viewButton.onclick = function () {

                window.location.href =
                    "ItemDetail.html?item_id=" + match.found_item_id;

            };

            actions.appendChild(viewButton);


            // ADMIN CONFIRM BUTTON
            if (
                role === "admin" &&
                match.match_status === "suggested"
            ) {

                const confirmButton = document.createElement("button");

                confirmButton.className = "green-btn";
                confirmButton.innerText = "Confirm Match";

                confirmButton.onclick = function () {
                    confirmMatch(match.match_id);
                };

                actions.appendChild(confirmButton);
            }


            // ADD TO CARD
            card.appendChild(status);
            card.appendChild(heading);
            card.appendChild(lostTitle);
            card.appendChild(lostDetails);
            card.appendChild(foundTitle);
            card.appendChild(foundDetails);
            card.appendChild(details);
            card.appendChild(actions);

            container.appendChild(card);

        });

    }

    catch (error) {

        console.log("Matches Error:", error);

        message.innerText = "Something went wrong.";

    }
}


// CONFIRM MATCH - ADMIN
async function confirmMatch(matchId) {

    const answer = confirm("Do you want to confirm this match?");

    if (!answer) {
        return;
    }

    try {

        const response = await fetch(
            `${API_URL}/api/admin/confirm-match/${matchId}`,
            {
                method: "PUT",
                credentials: "include"
            }
        );

        const result = await response.json();

        alert(result.message);

        if (response.ok) {
            loadMatches();
        }

    }

    catch (error) {

        console.log("Confirm Match Error:", error);

        alert("Unable to confirm match.");

    }
}
