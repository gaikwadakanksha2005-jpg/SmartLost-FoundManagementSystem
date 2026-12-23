
const API_URL = "http://10.98.223.129:5000";

/* GET STATUS CLASS */

function getStatusClass(status) {

    if (status == "Matched" || status == "Returned") {
        return "matched";
    }

    return "pending";
}


/* DISPLAY LOST ITEMS */


function displayLostItems(items) {

    let table = document.getElementById("recentLostItems");

    table.innerHTML = "";

    if (!items || items.length == 0) {

        table.innerHTML =
            "<tr><td colspan='5'>No lost items reported yet.</td></tr>";

        return;
    }

    items.forEach(function(item) {

        table.innerHTML += `
            <tr>
                <td>${item.name || "Not available"}</td>
                <td>${item.location || "Not available"}</td>
                <td>${item.date || "Not available"}</td>
                <td>
                    <span class="badge ${getStatusClass(item.status)}">
                        ${item.status || "Pending"}
                    </span>
                </td>
                <td>
                    <a href="ItemStatusHistory.html?item_id=${item.item_id}"
                        class="history-btn">
                        View History
                    </a>
                </td>
            </tr>
        `;

    });

}

/* DISPLAY FOUND ITEMS */


function displayFoundItems(items) {

    let table = document.getElementById("recentFoundItems");

    table.innerHTML = "";

    if (!items || items.length == 0) {

        table.innerHTML =
            "<tr><td colspan='5'>No found items reported yet.</td></tr>";

        return;
    }

    items.forEach(function(item) {

        table.innerHTML += `
            <tr>
                <td>${item.name || "Not available"}</td>
                <td>${item.location || "Not available"}</td>
                <td>${item.date || "Not available"}</td>
                <td>
                    <span class="badge ${getStatusClass(item.status)}">
                        ${item.status || "Pending"}
                    </span>
                </td>
                <td>
                   <a href="ItemStatusHistory.html?item_id=${item.item_id}"
                        class="history-btn">
                        View History
                    </a>
                </td>
            </tr>
        `;

    });

}

/* FETCH DASHBOARD DATA */

function loadDashboard() {

    fetch(`${API_URL}/api/student/dashboard-items`, {

        method: "GET",
        credentials: "include"

    })

    .then(function(response) {

        if (response.status == 401) {

            window.location.href = "Login.html";

            throw new Error("Please login first.");

        }

        if (!response.ok) {

            throw new Error("Unable to fetch dashboard data.");

        }

        return response.json();

    })

    .then(function(data) {

        /* STUDENT NAME */

        document.getElementById("welcomeUser").innerText =
            "Welcome Back, " + (data.student_name || "Student") + " 👋";


        /* TOTAL COUNTS */

        document.getElementById("lostCount").innerText =
            data.lost_count || 0;

        document.getElementById("foundCount").innerText =
            data.found_count || 0;

        document.getElementById("returnedCount").innerText =
            data.returned_count || 0;

        document.getElementById("pendingCount").innerText =
            data.pending_count || 0;


        /* DISPLAY RECENT ITEMS */

        displayLostItems(data.lost_items);

        displayFoundItems(data.found_items);

    })

    .catch(function(error) {

        console.log("Dashboard Error:", error);

        document.getElementById("welcomeUser").innerText =
            "Welcome to Smart Lost & Found";

        document.getElementById("recentLostItems").innerHTML =
            "<tr><td colspan='4'>Unable to load lost items.</td></tr>";

        document.getElementById("recentFoundItems").innerHTML =
            "<tr><td colspan='4'>Unable to load found items.</td></tr>";

    });

}


/* LOGOUT FUNCTION */

function logout() {

    fetch(`${API_URL}/api/logout`, {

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


/* LOAD DASHBOARD */

loadDashboard();
