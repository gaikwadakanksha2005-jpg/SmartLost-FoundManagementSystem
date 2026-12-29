
const API_URL = "http://127.0.0.1:5000/api/admin/users-report";

let reportGenerated = false;


// GENERATE USERS REPORT
async function generateUsersReport() {

    const fromDate = document.getElementById("fromDate").value;
    const toDate = document.getElementById("toDate").value;

    const totalUsers = document.getElementById("totalUsers");
    const tableBody = document.getElementById("usersTableBody");

    // CHECK DATE SELECTION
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
            alert(data.message || "Unable to generate users report");
            return;
        }

        // REPORT GENERATED SUCCESSFULLY
        reportGenerated = true;

        // DISPLAY TOTAL USERS
        totalUsers.innerText = data.total_users ?? 0;

        // CLEAR OLD TABLE DATA
        tableBody.innerHTML = "";

        // CHECK USERS AVAILABLE
        if (!data.users || data.users.length === 0) {

            tableBody.innerHTML = `
                <tr>
                    <td colspan="9">No users found for selected dates.</td>
                </tr>
            `;

            alert("Users report generated successfully!");
            return;
        }

        // DISPLAY USERS DETAILS
        data.users.forEach(user => {

            const row = document.createElement("tr");

            const values = [
                user.user_id,
                user.name,
                user.email,
                user.phone,
                user.role,
                user.class,
                user.division,
                user.rno,
                user.created_at
            ];

            values.forEach(value => {

                const cell = document.createElement("td");

                if (value !== null && value !== undefined) {
                    cell.textContent = value;
                } else {
                    cell.textContent = "-";
                }

                row.appendChild(cell);

            });

            tableBody.appendChild(row);

        });

        alert("Users report generated successfully!");

    } catch (error) {

        console.error("Users Report Error:", error);

        alert("Server connection error. Please try again.");

    }

}


// PRINT USERS REPORT
function printUsersReport() {

    if (!reportGenerated) {
        alert("Please generate the users report before printing.");
        return;
    }

    window.print();

}


// PAGE LOAD
document.addEventListener("DOMContentLoaded", function () {

    document.getElementById("generateReport")
        .addEventListener("click", generateUsersReport);

});
