
const API_URL = "http://127.0.0.1:5000/api/admin/matches-report";

let reportGenerated = false;


// GENERATE MATCHES REPORT
async function generateMatchesReport() {

    const fromDate = document.getElementById("fromDate").value;
    const toDate = document.getElementById("toDate").value;

    const table = document.getElementById("matchesTable");
    const total = document.getElementById("totalMatches");

    reportGenerated = false;

    // CHECK DATE
    if (!fromDate || !toDate) {
        alert("Please select both From Date and To Date.");
        return;
    }

    if (fromDate > toDate) {
        alert("From Date cannot be greater than To Date.");
        return;
    }

    table.innerHTML = `
        <tr>
            <td colspan="7">Loading report...</td>
        </tr>
    `;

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
            throw new Error(
                data.message || "Unable to generate report."
            );
        }

        // DISPLAY TOTAL MATCHES
        total.textContent = data.total_records ?? 0;

        table.innerHTML = "";

        // CHECK MATCHES
        if (!data.matches || data.matches.length === 0) {

            table.innerHTML = `
                <tr>
                    <td colspan="7">
                        No matches found for selected dates.
                    </td>
                </tr>
            `;

            return;
        }

        // DISPLAY MATCH DETAILS
        data.matches.forEach(match => {

            const row = document.createElement("tr");

            // FORMAT MATCH DATE AND TIME
            let formattedDate = "-";
            let formattedTime = "-";

            if (match.match_date) {

                const matchDate = new Date(
                    match.match_date.replace(" ", "T")
                );

                if (!isNaN(matchDate.getTime())) {

                    formattedDate = matchDate.toLocaleDateString("en-IN", {
                        day: "2-digit",
                        month: "2-digit",
                        year: "numeric"
                    });

                    formattedTime = matchDate.toLocaleTimeString("en-IN", {
                        hour: "2-digit",
                        minute: "2-digit",
                        hour12: true
                    });

                }
            }

            const values = [
                match.match_id,
                match.lost_item_name,
                match.found_item_name,
                match.lost_by,
                match.found_by,
                formattedDate + " " + formattedTime,
                match.match_status
            ];

            values.forEach(value => {

                const cell = document.createElement("td");

                cell.textContent = value ?? "-";

                row.appendChild(cell);

            });

            table.appendChild(row);

        });

        reportGenerated = true;

        alert("Matches report generated successfully!");

    }

    catch (error) {

        console.error("Matches Report Error:", error);

        total.textContent = "0";

        table.innerHTML = `
            <tr>
                <td colspan="7">
                    Unable to load matches report.
                </td>
            </tr>
        `;

        alert(error.message);

    }

}


// PRINT MATCHES REPORT
function printMatchesReport() {

    if (!reportGenerated) {

        alert("Please generate a matches report before printing.");

        return;
    }

    window.print();

}
