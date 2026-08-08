// =========================
// SECTION NAVIGATION
// =========================

function showSection(sectionId) {

    // Get all analysis sections
    const sections = document.querySelectorAll(".analysis-section");

    // Hide every section
    sections.forEach(function(section) {
        section.style.display = "none";
    });

    // Show the selected section
    const selectedSection = document.getElementById(sectionId);

    if (selectedSection) {
        selectedSection.style.display = "block";
    }

    // Scroll to the top of the content
    window.scrollTo({
        top: 0,
        behavior: "smooth"
    });
}


// =========================
// INITIAL PAGE
// =========================

// Show Overview when the website loads

document.addEventListener("DOMContentLoaded", function() {

    showSection("overview");

});