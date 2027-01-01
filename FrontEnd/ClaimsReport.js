
const API_URL = "http://127.0.0.1:5000/api/admin/claims-report";

let reportGenerated = false;


// GENERATE CLAIMS REPORT
async function generateClaimsReport() {

    const fromDate = document.getElementById("fromDate").value;
    const toDate = document.getElementById("toDate").value;

    const totalClaims = document.getElementById("totalClaims");
    const tableBody = document.getElementById("claimsTableBody");

    reportGenerated = false;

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
            alert(data.message || "Unable to generate claims report");
            return;
        }

        totalClaims.innerText = data.total_records ?? 0;

        tableBody.innerHTML = "";

        if (!data.claims || data.claims.length === 0) {

            tableBody.innerHTML = `
                <tr>
                    <td colspan="7">
                        No claims found for selected dates.
                    </td>
                </tr>
            `;

            return;
        }

        data.claims.forEach(claim => {

            const row = document.createElement("tr");

            const values = [
                claim.claim_id,
                claim.item_name,
                claim.claimed_by,
                claim.claim_date,
                claim.claim_description,
                claim.claim_status,
                claim.verified_by
            ];

            values.forEach(value => {

                const cell = document.createElement("td");

                cell.textContent =
                    value !== null &&
                    value !== undefined &&
                    value !== ""
                    ? value
                    : "-";

                row.appendChild(cell);

            });

            tableBody.appendChild(row);

        });

        reportGenerated = true;

        alert("Claims report generated successfully!");

    }

    catch (error) {

        console.error("Claims Report Error:", error);

        alert("Server connection error. Please try again.");

    }

}


// PRINT CLAIMS REPORT
function printClaimsReport() {

    if (!reportGenerated) {

        alert("Please generate a claims report before printing.");

        return;
    }

    window.print();
}
