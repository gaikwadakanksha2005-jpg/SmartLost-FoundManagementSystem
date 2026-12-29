
const API_URL = "http://127.0.0.1:5000/api/admin/lost-report";

let reportGenerated = false;


// GENERATE LOST ITEMS REPORT
async function generateLostReport() {

    const fromDate = document.getElementById("fromDate").value;
    const toDate = document.getElementById("toDate").value;

    const totalLost = document.getElementById("totalLost");
    const tableBody = document.getElementById("lostTableBody");


    // CHECK DATES
    if (!fromDate || !toDate) {
        alert("Please select From Date and To Date");
        return;
    }

    if (fromDate > toDate) {
        alert("From Date cannot be after To Date");
        return;
    }


    try {

        const response = await fetch(
            `${API_URL}?from_date=${fromDate}&to_date=${toDate}`,
            {
                method: "GET",
                credentials: "include"
            }
        );

        const data = await response.json();

        if (!response.ok) {
            alert(data.message || "Unable to generate lost items report");
            return;
        }

        // REPORT GENERATED
        reportGenerated = true;


        // DISPLAY TOTAL COUNT
        totalLost.innerText = data.total_records ?? 0;

        // CLEAR OLD TABLE DATA
        tableBody.innerHTML = "";


        // CHECK EMPTY RECORDS
        if (!data.items || data.items.length === 0) {

            tableBody.innerHTML = `
                <tr>
                    <td colspan="8">
                        No lost items found for selected dates.
                    </td>
                </tr>
            `;

            alert("Lost items report generated successfully!");
            return;
        }


        // DISPLAY LOST ITEMS
        data.items.forEach(item => {

            const row = document.createElement("tr");

            const values = [
                item.item_id,
                item.user_id ?? item.reported_by,
                item.item_name,
                item.category,
                item.description,
                item.location,
                item.report_date,
                item.status
            ];

            values.forEach(value => {

                const cell = document.createElement("td");

                cell.textContent =
                    value !== null && value !== undefined ? value : "-";

                row.appendChild(cell);

            });

            tableBody.appendChild(row);

        });

        alert("Lost items report generated successfully!");

    }

    catch (error) {

        console.error("Lost Items Report Error:", error);

        alert("Server connection error. Please try again.");

    }

}

// PRINT LOST ITEMS REPORT
function printLostReport() {

    if (!reportGenerated) {
        alert("Please generate the lost items report before printing.");
        return;
    }

    window.print();

}

// BUTTON EVENT
document.addEventListener("DOMContentLoaded", function () {

    document.getElementById("generateReport")
        .addEventListener("click", generateLostReport);

});
