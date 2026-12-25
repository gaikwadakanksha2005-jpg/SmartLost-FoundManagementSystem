
const API_URL = "http://127.0.0.1:5000/api/admin/claims-report";


async function generateClaimsReport() {

    const fromDate = document.getElementById("fromDate").value;
    const toDate = document.getElementById("toDate").value;

    const totalClaims = document.getElementById("totalClaims");
    const tableBody = document.getElementById("claimsTableBody");

    // CHECK DATE
    if (!fromDate || !toDate) {
        alert("Please select From Date and To Date");
        return;
    }

    // CHECK DATE RANGE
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

        // DISPLAY TOTAL CLAIMS
        totalClaims.innerText = data.total_records ?? 0;

        // CLEAR OLD RECORDS
        tableBody.innerHTML = "";

        // CHECK CLAIM RECORDS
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

        // DISPLAY CLAIM RECORDS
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

        alert("Claims report generated successfully!");

    }

    catch (error) {

        console.error("Claims Report Error:", error);

        alert("Server connection error. Please try again.");

    }

}
