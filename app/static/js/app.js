
document.addEventListener("DOMContentLoaded", function () {
    const dateElement = document.getElementById("current-date");

    if (dateElement) {
        const today = new Date();

        dateElement.textContent = today.toLocaleDateString("fr-FR", {
            day: "2-digit",
            month: "long",
            year: "numeric"
        });
    }

    console.log("RestoManager frontend initialized");
});
