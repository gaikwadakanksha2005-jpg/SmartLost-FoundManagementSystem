
const API_URL = "http://127.0.0.1:5000";


// DISPLAY NAVBAR ACCORDING TO ROLE
function displayNavbar(role) {

    const navbar = document.getElementById("navbar");

    if (role === "admin") {

        navbar.innerHTML = `
            <a href="Admin.html">Dashboard</a>
            <a href="Admin.html#reportsSection">Reports</a>
            <a href="Matches.html">Matches</a>
            <a href="Notifications.html" class="active">
                🔔 Notifications
            </a>
            <a href="#" class="logout-link"
               onclick="logout(); return false;">
                Logout
            </a>
        `;

    } else {

        navbar.innerHTML = `
            <a href="Home.html">Home</a>
            <a href="Dashboard.html">Dashboard</a>
            <a href="LostItems.html">Lost Items</a>
            <a href="FoundItems.html">Found Items</a>
            <a href="Notifications.html" class="active">
                🔔 Notifications
            </a>
            <a href="#" class="logout-link"
               onclick="logout(); return false;">
                Logout
            </a>
        `;
    }
}


// LOAD NOTIFICATIONS
function loadNotifications() {

    let message = document.getElementById("notificationMessage");
    let container = document.getElementById("notificationContainer");

    message.innerHTML = "Loading notifications...";

    // ROLE DETECTION - SAME LOGIC AS MATCHES.JS
    fetch(`${API_URL}/api/admin/matches`, {
        method: "GET",
        credentials: "include"
    })

    .then(function(response) {

        if (response.status === 401) {
            window.location.href = "Login.html";
            throw new Error("Please login first.");
        }

        // If admin API returns 403, check student API
        if (response.status === 403) {

            return fetch(`${API_URL}/api/student/matches`, {
                method: "GET",
                credentials: "include"
            })

            .then(function(studentResponse) {

                if (studentResponse.status === 401) {
                    window.location.href = "Login.html";
                    throw new Error("Please login first.");
                }

                if (!studentResponse.ok) {
                    throw new Error("Unable to identify user role.");
                }

                return "student";
            });
        }

        if (!response.ok) {
            throw new Error("Unable to identify user role.");
        }

        return "admin";
    })

    .then(function(role) {

        // DISPLAY ROLE-BASED NAVBAR
        displayNavbar(role);

        // FETCH NOTIFICATIONS
        return fetch(`${API_URL}/api/notifications`, {
            method: "GET",
            credentials: "include"
        });
    })

    .then(function(response) {

        if (response.status === 401) {
            window.location.href = "Login.html";
            throw new Error("Please login first.");
        }

        if (!response.ok) {
            throw new Error("Unable to load notifications.");
        }

        return response.json();
    })

    .then(function(data) {

        container.innerHTML = "";
        message.innerHTML = "";

        if (data.length === 0) {

            container.innerHTML = "No notifications available.";
            return;
        }

        data.forEach(function(notification) {

            container.innerHTML += `
                <div class="notification-card">

                    <p>${notification.message}</p>

                    <small>${notification.created_at}</small>

                    <p>
                        Status:
                        ${notification.is_read ? "Read" : "Unread"}
                    </p>

                    ${
                        notification.is_read
                        ? ""
                        : `
                            <button onclick="markAsRead(${notification.notification_id})">
                                Mark as Read
                            </button>
                        `
                    }

                </div>
            `;
        });
    })

    .catch(function(error) {

        console.log("Notification Error:", error);

        if (error.message !== "Please login first.") {
            message.innerHTML = "Unable to load notifications.";
        }
    });
}


// MARK AS READ
function markAsRead(id) {

    fetch(`${API_URL}/api/notifications/read/${id}`, {
        method: "PUT",
        credentials: "include"
    })

    .then(function(response) {

        if (response.status === 401) {
            window.location.href = "Login.html";
            throw new Error("Please login first.");
        }

        if (!response.ok) {
            throw new Error("Unable to mark notification as read.");
        }

        return response.json();
    })

    .then(function(data) {

        alert(data.message);

        loadNotifications();
    })

    .catch(function(error) {

        console.log("Mark as Read Error:", error);

        if (error.message !== "Please login first.") {
            alert("Unable to mark notification as read.");
        }
    });
}


// LOGOUT FUNCTION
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


// LOAD WHEN PAGE OPENS
loadNotifications();
