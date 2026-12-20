
 // Map location values
let latitude = null;
let longitude = null;
let marker = null;


// Set today's date
document.getElementById("lostDate").valueAsDate = new Date();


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


// Permanent IMCC Campus Marker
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

    navigator.geolocation.getCurrentPosition(function(pos) {

        let lat = pos.coords.latitude;
        let lng = pos.coords.longitude;

        if (!puneBounds.contains([lat, lng])) {

            alert("Your current location is outside Pune city.");
            return;

        }

        map.setView([lat, lng], 17);

        selectLocation(lat, lng);

    }, function() {

        alert("Location permission denied. Please click on map.");

    });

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
    }

};


// Report Lost Item
function reportItem() {

    if (latitude == null || longitude == null) {

        alert("Please select location on map");
        return;

    }

    let formData = new FormData();

    formData.append("name", document.getElementById("itemName").value);
    formData.append("category", document.getElementById("category").value);
    formData.append("location", document.getElementById("location").value);
    formData.append("date", document.getElementById("lostDate").value);
    formData.append("description", document.getElementById("description").value);

    formData.append("latitude", latitude);
    formData.append("longitude", longitude);


    let photo = document.getElementById("photo").files[0];

    if (photo) {
        formData.append("photo", photo);
    }


    fetch("http://127.0.0.1:5000/api/item", {

        method: "POST",
        credentials: "include",
        body: formData

    })

    .then(function(response) {

    if (response.ok) {

        window.location.replace(
            "http://127.0.0.1:5500/FrontEnd/LostItems.html"
        );

        return;
    }

    return response.json().then(function(data) {

        alert(data.message || "Unable to report lost item");

        if (response.status == 401) {

            window.location.href =
                "http://127.0.0.1:5500/FrontEnd/Login.html";
        }

    });

})
    .catch(function(error) {

        console.log("Error:", error);
        alert("Something went wrong");

    });

}
