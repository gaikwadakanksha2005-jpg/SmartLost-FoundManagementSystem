
const API_URL = "http://127.0.0.1:5000";


// LOAD ITEM STATUS HISTORY
document.addEventListener("DOMContentLoaded", function () {

    const urlParams = new URLSearchParams(window.location.search);

    const itemId = urlParams.get("item_id");

    const container = document.getElementById("itemStatusContainer");

    if (!itemId) {
        container.innerHTML = "<p class='no-history'>Item ID not found.</p>";
        return;
    }

    fetch(API_URL + "/api/item-status-history/" + itemId, {
        method: "GET",
        credentials: "include"
    })

    .then(function(response) {

        if (response.status === 401) {
            throw new Error("Please login first.");
        }

        if (!response.ok) {
            throw new Error("Unable to load status history.");
        }

        return response.json();
    })

    .then(function(data) {

        container.innerHTML = "";

        if (data.length === 0) {
            container.innerHTML =
                "<p class='no-history'>No status history available.</p>";
            return;
        }

        data.forEach(function(item) {

            let card = document.createElement("div");
            card.className = "history-card";

            let heading = document.createElement("h3");
            heading.textContent = "Item Status Update";

            let oldStatus = document.createElement("p");
            oldStatus.textContent = "Old Status: " + item.old_status;

            let newStatus = document.createElement("p");
            newStatus.className = "status";
            newStatus.textContent = "New Status: " + item.new_status;

            let updatedBy = document.createElement("p");
            updatedBy.textContent =
                "Updated By: " + (item.updated_by_name || "Unknown");

            let remarks = document.createElement("p");
            remarks.textContent =
                "Remarks: " + (item.remarks || "No remarks");

            let date = document.createElement("p");
            date.textContent =
                "Updated At: " + (item.updated_at || "Not available");

            card.appendChild(heading);
            card.appendChild(oldStatus);
            card.appendChild(newStatus);
            card.appendChild(updatedBy);
            card.appendChild(remarks);
            card.appendChild(date);

            container.appendChild(card);

        });

    })

    .catch(function(error) {

        container.innerHTML =
            "<p class='no-history'>" + error.message + "</p>";

    });

});
