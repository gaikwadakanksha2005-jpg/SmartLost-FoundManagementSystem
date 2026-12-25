
const API_URL = "http://127.0.0.1:5000";

const QR_IMAGE_PATH = "http://127.0.0.1:5500/FrontEnd/QR/";


// LOAD QR CODES
async function loadQRCodes() {

    const qrList = document.getElementById("qrList");

    try {

        const response = await fetch(
            `${API_URL}/api/qr/my`,
            {
                method: "GET",
                credentials: "include"
            }
        );

        const data = await response.json();

        if (!response.ok) {

            qrList.textContent =
                data.message || "Unable to load QR codes.";

            return;
        }

        if (!Array.isArray(data) || data.length === 0) {

            qrList.textContent = "No QR codes available yet.";

            return;
        }

        qrList.innerHTML = "";

        data.forEach(qr => {

            const card = document.createElement("div");

            card.className = "qr-card";

            const heading = document.createElement("h3");
            heading.textContent = qr.name;

            const itemId = document.createElement("p");
            itemId.textContent = "Item ID: " + qr.item_id;

            const type = document.createElement("p");
            type.textContent = "Type: " + qr.type;

            const imageURL = QR_IMAGE_PATH + qr.qr_image;

            const image = document.createElement("img");

            image.src = imageURL;
            image.alt = "QR Code for " + qr.name;
            image.width = 200;
            image.height = 200;

            const downloadLink = document.createElement("a");

            downloadLink.href = imageURL;
            downloadLink.download = qr.qr_image;

            const downloadButton = document.createElement("button");

            downloadButton.type = "button";
            downloadButton.textContent = "Download QR";

            downloadLink.appendChild(downloadButton);

            card.appendChild(heading);
            card.appendChild(itemId);
            card.appendChild(type);
            card.appendChild(image);
            card.appendChild(document.createElement("br"));
            card.appendChild(downloadLink);

            qrList.appendChild(card);

        });

    } catch (error) {

        console.log("QR Loading Error:", error);

        qrList.textContent = "Server connection failed.";

    }
}


// QR IMAGE UPLOAD AND SCAN

const qrImageInput = document.getElementById("qrImageInput");

const scanMessage = document.getElementById("scanMessage");

const canvas = document.getElementById("qrCanvas");

const context = canvas.getContext("2d");


qrImageInput.addEventListener("change", function () {

    const file = this.files[0];

    if (!file) {
        return;
    }

    if (!file.type.startsWith("image/")) {

        scanMessage.textContent = "Please upload a valid image.";

        return;
    }

    if (typeof jsQR === "undefined") {

        scanMessage.textContent = "QR scanner library not loaded.";

        return;
    }

    scanMessage.textContent = "Scanning QR image...";

    const image = new Image();

    const imageURL = URL.createObjectURL(file);

    image.onload = function () {

        canvas.width = image.naturalWidth;
        canvas.height = image.naturalHeight;

        context.drawImage(
            image,
            0,
            0,
            canvas.width,
            canvas.height
        );

        const imageData = context.getImageData(
            0,
            0,
            canvas.width,
            canvas.height
        );

        const qrCode = jsQR(
            imageData.data,
            imageData.width,
            imageData.height,
            {
                inversionAttempts: "attemptBoth"
            }
        );

        URL.revokeObjectURL(imageURL);

        if (!qrCode) {

            scanMessage.textContent =
                "QR Code not detected. Please upload a clear QR image.";

            return;
        }

        openItemDetails(qrCode.data);

    };

    image.onerror = function () {

        URL.revokeObjectURL(imageURL);

        scanMessage.textContent = "Unable to read the uploaded image.";

    };

    image.src = imageURL;

});


// VALIDATE QR URL AND OPEN ITEM DETAILS

function openItemDetails(qrValue) {

    try {

        const url = new URL(qrValue);

        // Allow only our project ItemDetail page

        if (
            url.origin !== "http://127.0.0.1:5500" ||
            url.pathname !== "/FrontEnd/ItemDetail.html"
        ) {

            scanMessage.textContent = "Invalid QR Code.";

            return;
        }

        const itemId = url.searchParams.get("id");

        const itemType = url.searchParams.get("type");

        if (
            !itemId ||
            !/^\d+$/.test(itemId) ||
            (itemType !== "lost" && itemType !== "found")
        ) {

            scanMessage.textContent = "Invalid item information in QR Code.";

            return;
        }

        scanMessage.textContent = "QR Code scanned successfully.";

        window.location.href = url.href;

    } catch (error) {

        console.log("QR Validation Error:", error);

        scanMessage.textContent = "Invalid QR Code data.";

    }

}


// LOAD QR CODES WHEN PAGE OPENS

loadQRCodes();
