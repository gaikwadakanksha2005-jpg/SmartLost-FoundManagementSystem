let itemList = document.getElementById("itemList");
let allItems = [];
let selectedCategory = "All";


// Get Lost Items
fetch("http://127.0.0.1:5000/api/item?type=lost",  {
    credentials: "include"
})
.then(function(response) {
    return response.json();
})
.then(function(items) {
    allItems = items;
    showItems();
})
.catch(function(error) {
    itemList.innerHTML = "<p class='empty'>Unable to load lost items.</p>";
    console.log("Error:", error);
});


// Format Date
function formatDate(dateString) {

    if (!dateString) {
        return "";
    }

    let date = new Date(dateString);

    if (isNaN(date)) {
        return dateString;
    }

    let day = String(date.getUTCDate()).padStart(2, "0");
    let month = String(date.getUTCMonth() + 1).padStart(2, "0");
    let year = date.getUTCFullYear();

    return day + "-" + month + "-" + year;
}


// Display Lost Items
function showItems() {

    let searchText = document.getElementById("search").value.toLowerCase().trim();

    itemList.innerHTML = "";

    let count = 0;

    for (let i = 0; i < allItems.length; i++) {

        let item = allItems[i];

        let itemCategory = String(item.category || "").trim().toLowerCase();
        let filterCategory = selectedCategory.trim().toLowerCase();

        if (filterCategory != "all" && itemCategory != filterCategory) {
            continue;
        }

        let name = String(item.name || "").toLowerCase();
        let location = String(item.location || "").toLowerCase();
        let category = String(item.category || "").toLowerCase();

        if (!name.includes(searchText) &&
            !location.includes(searchText) &&
            !category.includes(searchText)) {
            continue;
        }

        count++;

        let card = document.createElement("div");
        card.className = "item-card";

        let status = item.status || "Pending";
        let badgeClass = "badge-" + status.toLowerCase();

        let html = "";

        // Display Image
        if (item.image) {
            html += '<img src="Images/Lost/' + item.image + '" alt="Lost Item">';
        }
        else {
            html += '<div class="no-photo">📦</div>';
        }

        html += '<div class="card-body">';
        html += "<h3>" + (item.name || "") + "</h3>";
        html += "<p>📍 " + (item.location || "") +
                " • " + formatDate(item.date) + "</p>";

        html += '<span class="badge ' + badgeClass + '">' +
                status + "</span>";

        html += "</div>";

        
        html += '<a class="view-btn" href="ItemDetail.html?id=' +
        item.item_id + '&type=lost">View Details</a>';

        card.innerHTML = html;

        itemList.appendChild(card);
    }

    if (count == 0) {
        itemList.innerHTML = "<p class='empty'>No lost items found.</p>";
    }
}


// Search
document.getElementById("search").addEventListener("input", function() {
    showItems();
});


// Category Filter
document.querySelectorAll(".filter").forEach(function(btn) {

    btn.onclick = function() {

        document.querySelectorAll(".filter").forEach(function(b) {
            b.classList.remove("active");
        });

        btn.classList.add("active");

        selectedCategory = btn.dataset.category;

        showItems();
    };

});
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