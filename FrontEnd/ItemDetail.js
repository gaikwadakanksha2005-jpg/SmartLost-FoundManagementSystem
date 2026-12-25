
const API_URL = "http://127.0.0.1:5000";
const IMAGE_BASE_URL = "http://127.0.0.1:5500/FrontEnd/Images/";

const details = document.getElementById("details");

const params = new URLSearchParams(window.location.search);

const itemId = params.get("item_id") || params.get("id");
const itemType = params.get("type") || "found";


// CHECK ITEM ID AND TYPE
if (!itemId || (itemType !== "found" && itemType !== "lost")) {

    details.innerHTML = "Invalid item details.";

} else {

    let apiURL = itemType === "found"
        ? API_URL + "/api/found-items"
        : API_URL + "/api/item?type=lost";

    fetch(apiURL)

        .then(response => {

            if (!response.ok) {
                throw new Error("Unable to fetch item");
            }

            return response.json();
        })

        .then(items => {

            const item = items.find(
                item => String(item.item_id) === String(itemId)
            );

            if (!item) {
                details.innerHTML = "Item not found.";
                return;
            }

            displayDetails(item);

        })

        .catch(error => {

            console.log(error);
            details.innerHTML = "Unable to load item details.";

        });
}


// DISPLAY ITEM DETAILS
function displayDetails(item) {

    details.innerHTML = "";

    const image = document.createElement("img");

    image.className = "top-img";
    image.alt = item.name;

    if (item.image) {

        image.src = IMAGE_BASE_URL +
            (itemType === "found" ? "Found/" : "Lost/") +
            item.image;
    }

    details.appendChild(image);

    const content = document.createElement("div");

    content.className = "details";

    content.innerHTML = `
        <p class="tag">${itemType.toUpperCase()} ITEM</p>

        <h1>${item.name || "Item Name"}</h1>

        <p class="grey">
            📍 ${item.location || "Not available"}
            📅 ${formatDate(item.date)}
        </p>

        <div class="info-row">
            <p><b>Category:</b> ${item.category || "Not available"}</p>
            <p><b>Status:</b> ${item.status || "Pending"}</p>
        </div>

        <p><b>Description:</b></p>
        <p class="grey">${item.description || "Not available"}</p>

        <p><b>Location Coordinates:</b></p>

        <p class="grey">
            Latitude: ${item.latitude || "Not available"}
            | Longitude: ${item.longitude || "Not available"}
        </p>
    `;


    // CLAIM BUTTON FOR FOUND ITEMS
    // Show button when status is Pending or Matched

    if (
        itemType === "found" &&
        (
            item.status === "Pending" ||
            item.status === "Matched"
        )
    ) {

        const claimButton = document.createElement("button");

        claimButton.className = "claim-btn";

        claimButton.innerText = "Claim This Item";

        claimButton.onclick = function () {

            window.location.href =
                "ClaimForm.html?item_id=" + item.item_id;
        };

        content.appendChild(claimButton);
    }


    // BACK BUTTON
    const backButton = document.createElement("button");

    backButton.className = "white-btn";

    backButton.innerText = "Back";

    backButton.onclick = function () {

        window.location.href =
            itemType === "found" ? "FoundItems.html" : "LostItems.html";
    };

    content.appendChild(backButton);

    details.appendChild(content);
}


// FORMAT DATE
function formatDate(dateString) {

    if (!dateString) {
        return "Not available";
    }

    const date = new Date(dateString);

    if (isNaN(date)) {
        return dateString;
    }

    return String(date.getUTCDate()).padStart(2, "0") + "-" +
        String(date.getUTCMonth() + 1).padStart(2, "0") + "-" +
        date.getUTCFullYear();
}
