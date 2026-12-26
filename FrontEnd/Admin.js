
const API_URL = "http://127.0.0.1:5000";


// LOAD ADMIN DASHBOARD
document.addEventListener("DOMContentLoaded", function () {
    loadAdminStats();
    loadAllReports();
});


// LOAD DASHBOARD COUNTS
function loadAdminStats() {

    fetch(`${API_URL}/api/admin/stats`, {
        method: "GET",
        credentials: "include"
    })
    .then(response => {
        if (!response.ok) {
            throw new Error("Unable to load dashboard stats");
        }
        return response.json();
    })
    .then(data => {
        document.getElementById("totalReports").innerText =
            data.total_reports || 0;

        document.getElementById("pendingClaims").innerText =
            data.pending_claims || 0;

        document.getElementById("matchedItems").innerText =
            data.matched || 0;

        document.getElementById("returnedItems").innerText =
            data.returned || 0;
    })
    .catch(error => {
        console.log("Dashboard Error:", error);
    });
}


// LOAD ALL REPORTS
function loadAllReports() {

    Promise.all([
        fetch(`${API_URL}/api/admin/all-items`, {
            credentials: "include"
        }).then(response => response.json()),

        fetch(`${API_URL}/api/admin/pending-claims`, {
            credentials: "include"
        }).then(response => response.json()),

        fetch(`${API_URL}/api/admin/approved-claims`, {
            credentials: "include"
        }).then(response => response.json()),

        // Fetch all claims only for displaying Claimed By name.
        // No separate Claim History table is created.
        fetch(`${API_URL}/api/admin/claim-history`, {
            credentials: "include"
        }).then(response => response.json())
    ])
    .then(([items, pendingClaims, approvedClaims, allClaims]) => {

        const tableBody = document.getElementById("itemsTableBody");
        tableBody.innerHTML = "";

        if (!Array.isArray(items) || items.length === 0) {
            tableBody.innerHTML =
                `<tr><td colspan="7">No reports found</td></tr>`;
            return;
        }

        if (!Array.isArray(pendingClaims)) pendingClaims = [];
        if (!Array.isArray(approvedClaims)) approvedClaims = [];
        if (!Array.isArray(allClaims)) allClaims = [];

        items.sort((a, b) =>
            new Date(b.date) - new Date(a.date)
        );

        items.forEach(item => {

            // Find pending claim for this item
            const pendingClaim = pendingClaims.find(
                claim => Number(claim.item_id) === Number(item.item_id)
            );

            // Find approved claim for this item
            const approvedClaim = approvedClaims.find(
                claim => Number(claim.item_id) === Number(item.item_id)
            );

            // Find latest claim for displaying Claimed By
            const itemClaims = allClaims
                .filter(claim =>
                    Number(claim.item_id) === Number(item.item_id)
                )
                .sort((a, b) =>
                    new Date(b.claim_date) - new Date(a.claim_date)
                );

            const latestClaim = itemClaims.length > 0
                ? itemClaims[0]
                : null;

            // Claimed By name remains visible after approval/rejection
            const claimedBy =
                latestClaim?.student_name ||
                pendingClaim?.student_name ||
                approvedClaim?.student_name ||
                "-";

            let status = item.status || "Pending";
            let action = "-";

            // Pending claim
            if (pendingClaim) {

                status = "Claim Pending";

                action = `
                    <button onclick="approveClaim(${pendingClaim.claim_id})">
                        Approve
                    </button>

                    <button onclick="rejectClaim(${pendingClaim.claim_id})">
                        Reject
                    </button>
                `;
            }

            // Approved claim
            else if (approvedClaim) {

                if (approvedClaim.item_status === "Returned") {

                    status = "Returned";
                    action = "-";

                } else {

                    status = "Handover Pending";

                    action = `
                        <button onclick="completeHandover(${approvedClaim.claim_id})">
                            Complete Handover
                        </button>
                    `;
                }
            }

            // Rejected claim
            else if (
                latestClaim &&
                latestClaim.claim_status === "rejected"
            ) {
                status = "Claim Rejected";
                action = "-";
            }

            const row = document.createElement("tr");

            row.innerHTML = `
                <td>${item.item_name || "-"}</td>
                <td>${item.student_name || "-"}</td>
                <td>${claimedBy}</td>
                <td>${item.type || "-"}</td>
                <td>${item.date || "-"}</td>
                <td>${status}</td>
                <td>${action}</td>
            `;

            tableBody.appendChild(row);
        });

    })
    .catch(error => {
        console.log("Reports Error:", error);

        document.getElementById("itemsTableBody").innerHTML =
            `<tr><td colspan="7">Unable to load reports</td></tr>`;
    });
}


// APPROVE CLAIM
function approveClaim(claimId) {

    fetch(`${API_URL}/api/admin/approve-claim/${claimId}`, {
        method: "PUT",
        credentials: "include"
    })
    .then(response => response.json())
    .then(data => {

        alert(data.message || "Claim approved successfully");

        loadAdminStats();
        loadAllReports();

    })
    .catch(error => {
        console.log("Approve Error:", error);
        alert("Unable to approve claim");
    });
}


// REJECT CLAIM
function rejectClaim(claimId) {

    fetch(`${API_URL}/api/admin/reject-claim/${claimId}`, {
        method: "PUT",
        credentials: "include"
    })
    .then(response => response.json())
    .then(data => {

        alert(data.message || "Claim rejected successfully");

        loadAdminStats();
        loadAllReports();

    })
    .catch(error => {
        console.log("Reject Error:", error);
        alert("Unable to reject claim");
    });
}


// COMPLETE HANDOVER
function completeHandover(claimId) {

    fetch(`${API_URL}/api/admin/complete-handover/${claimId}`, {
        method: "PUT",
        credentials: "include"
    })
    .then(response => response.json())
    .then(data => {

        alert(data.message || "Handover completed successfully");

        loadAdminStats();
        loadAllReports();

    })
    .catch(error => {
        console.log("Handover Error:", error);
        alert("Unable to complete handover");
    });
}


// FILTER REPORTS
function filterReports(type, btn) {

    const rows = document.querySelectorAll("#itemsTableBody tr");

    rows.forEach(row => {

        const itemType = row.cells[3]?.innerText.toLowerCase();

        if (type === "all" || itemType === type.toLowerCase()) {
            row.style.display = "";
        } else {
            row.style.display = "none";
        }
    });

}
