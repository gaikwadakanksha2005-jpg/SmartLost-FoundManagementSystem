
// Map location values
let latitude = null;
let longitude = null;
let marker = null;


// Set today's date and current time
let now = new Date();

now.setMinutes(now.getMinutes() - now.getTimezoneOffset());

document.getElementById("lostDate").value =
    now.toISOString().slice(0, 16);


// Pune City Boundary
let puneBounds = L.latLngBounds(
    [18.40, 73.75],
    [18.65, 74.00]
);


// IMCC Campus Location
let imccLat = 18.5044;
let imccLng = 73.81709;


// Create Map near IMCC
let map = L.map("map", {
    maxBounds: puneBounds,
    maxBoundsViscosity: 1.0,
    minZoom: 11
}).setView([imccLat, imccLng], 18);


// OpenStreetMap
L.tileLayer("https://{s}.tile.openstreetmap.org/{z}/{x}/{y}.png", {
    attribution: '&copy; OpenStreetMap contributors',
    minZoom: 11,
    maxZoom: 19
}).addTo(map);


// Permanent IMCC Marker
let imccMarker = L.marker([imccLat, imccLng]).addTo(map);

imccMarker.bindPopup(
    "<b>MES IMCC Campus</b><br>Mayur Colony, Kothrud, Pune"
).openPopup();


// Select Lost Item Location
function selectLocation(lat, lng) {

    latitude = lat;
    longitude = lng;

    if (marker) {
        map.removeLayer(marker);
    }

    marker = L.marker([lat, lng]).addTo(map);

    document.getElementById("coordinates").innerText =
        "Selected: " + lat.toFixed(5) + ", " + lng.toFixed(5);
}


// Click on Map
map.on("click", function(e) {

    selectLocation(e.latlng.lat, e.latlng.lng);

});


// Use My Location
document.getElementById("currentBtn").onclick = function() {

    navigator.geolocation.getCurrentPosition(

        function(pos) {

            let lat = pos.coords.latitude;
            let lng = pos.coords.longitude;

            if (!puneBounds.contains([lat, lng])) {

                alert("Your current location is outside Pune city.");
                return;

            }

            map.setView([lat, lng], 17);

            selectLocation(lat, lng);

        },

        function() {

            alert("Location permission denied. Please click on map.");

        }

    );

};


// Image Preview
document.getElementById("photo").onchange = function() {

    let file = this.files[0];

    if (file) {

        let reader = new FileReader();

        reader.onload = function() {

            let img = document.getElementById("preview");

            img.src = reader.result;

            img.style.display = "block";

        };

        reader.readAsDataURL(file);

    } else {

        document.getElementById("preview").style.display = "none";

    }

};


// Form Submission
document.getElementById("lostForm").addEventListener("submit", function(event) {

    event.preventDefault();

    reportItem();

});


// Report Lost Item
function reportItem() {

    console.log("ReportItem function called");


    if (latitude === null || longitude === null) {

        alert("Please select location on map.");

        return;

    }


    let secretAnswer =
        document.getElementById("secretAnswer").value.trim();


    if (secretAnswer === "") {

        alert("Please enter Secret Answer.");

        return;

    }


    let formData = new FormData();


    formData.append(
        "name",
        document.getElementById("itemName").value.trim()
    );

    formData.append(
        "category",
        document.getElementById("category").value
    );

    formData.append(
        "location",
        document.getElementById("location").value.trim()
    );

    formData.append(
        "date",
        document.getElementById("lostDate").value
    );

    formData.append(
        "description",
        document.getElementById("description").value.trim()
    );


    // SECRET QUESTION AND ANSWER
    formData.append(
        "secret_question",
        document.getElementById("secretQuestion").value
    );

    formData.append(
        "secret_answer",
        secretAnswer
    );


    formData.append("latitude", latitude);

    formData.append("longitude", longitude);


    // PHOTO IS OPTIONAL
    let photo = document.getElementById("photo").files[0];

    if (photo) {

        formData.append("photo", photo);

    }


    console.log("Sending request to backend...");


    fetch("http://127.0.0.1:5000/api/item", {

        method: "POST",

        credentials: "include",

        body: formData

    })

    .then(function(response) {

        console.log("API Status:", response.status);

        return response.json().then(function(data) {

            console.log("Backend Response:", data);


            if (!response.ok) {

                if (response.status === 401) {

                    alert("Please login again.");

                    window.location.href = "Login.html";

                    return;

                }

                throw new Error(
                    data.message || "Unable to report lost item."
                );

            }


            alert("Lost item reported successfully!");

            window.location.href = "LostItems.html";

        });

    })

    .catch(function(error) {

        console.error("Lost Report Error:", error);

        alert(error.message || "Something went wrong. Please try again.");

    });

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
