
const menuBtn = document.getElementById("menuBtn");
const navLinks = document.querySelector(".nav-links");

menuBtn.addEventListener("click", () => {
    navLinks.classList.toggle("open");
});

// Close mobile navigation after clicking a link
document.querySelectorAll(".nav-links a").forEach(link => {
    link.addEventListener("click", () => {
        navLinks.classList.remove("open");
    });
});

// Student budget calculator
const expenseInputs = document.querySelectorAll(".expense");

function calculateBudget() {
    let total = 0;

    expenseInputs.forEach(input => {
        let value = Number(input.value);

        if (!Number.isFinite(value) || value < 0) {
            value = 0;
        }

        total += value;
    });

    document.getElementById("monthlyTotal").textContent =
        "₹" + total.toLocaleString("en-IN");

    document.getElementById("yearlyTotal").textContent =
        "Yearly estimate: ₹" + (total * 12).toLocaleString("en-IN");
}

expenseInputs.forEach(input => {
    input.addEventListener("input", calculateBudget);
});

// Homepage search
function performSearch() {
    const query = document.getElementById("mainSearch")
        .value.trim().toLowerCase();

    if (!query) {
        alert("Please enter something to search.");
        return;
    }

    const sections = [
        { words: ["college", "coep", "vit", "pict", "mit", "pccoe"], id: "colleges" },
        { words: ["pg", "hostel", "room", "stay"], id: "stays" },
        { words: ["food", "mess", "tiffin", "restaurant"], id: "food" },
        { words: ["pune", "tourist", "places", "travel", "explore"], id: "explore" }
    ];

    const match = sections.find(section =>
        section.words.some(word => query.includes(word))
    );

    if (match) {
        document.getElementById(match.id).scrollIntoView({
            behavior: "smooth"
        });
    } else {
        alert("No matching category found. Try Colleges, PG, Food or Explore Pune.");
    }
}

document.getElementById("searchBtn")
    .addEventListener("click", performSearch);

document.getElementById("mainSearch")
    .addEventListener("keydown", event => {
        if (event.key === "Enter") {
            performSearch();
        }
    });

calculateBudget();
