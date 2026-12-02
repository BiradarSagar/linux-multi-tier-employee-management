
// =========================================
// 1. LIVE EMPLOYEE SEARCH
// =========================================

const searchInput = document.getElementById("employeeSearch");

if (searchInput) {

    searchInput.addEventListener("input", function () {

        const searchValue = searchInput.value.toLowerCase().trim();

        const employeeRows = document.querySelectorAll(".employee-row");

        const noResultsMessage = document.getElementById("noSearchResults");

        let visibleCount = 0;

        employeeRows.forEach(function (row) {

            const employeeData = row.textContent.toLowerCase();

            if (employeeData.includes(searchValue)) {

                row.style.display = "";

                visibleCount++;

            } else {

                row.style.display = "none";

            }

        });

        // Display a message when no employees match
        if (noResultsMessage) {

            noResultsMessage.hidden = visibleCount !== 0;

        }

    });

}


// =========================================
// 2. DELETE EMPLOYEE CONFIRMATION
// =========================================

const deleteForms = document.querySelectorAll(".delete-form");

deleteForms.forEach(function (form) {

    form.addEventListener("submit", function (event) {

        const confirmed = confirm(
            "Are you sure you want to delete this employee?"
        );

        if (!confirmed) {

            event.preventDefault();

        }

    });

});

