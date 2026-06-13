// ===============================
// 🌍 PopLab JavaScript
// ===============================

console.log("PopLab Loaded Successfully 🚀");

// -------------------------------
// Smooth Fade-In Animation
// -------------------------------

window.addEventListener("load", () => {
    document.body.classList.add("loaded");
});

// -------------------------------
// Button Hover Animation
// -------------------------------

const buttons = document.querySelectorAll("button, a");

buttons.forEach(btn => {

    btn.addEventListener("mouseenter", () => {
        btn.style.transform = "scale(1.05)";
        btn.style.transition = "0.2s";
    });

    btn.addEventListener("mouseleave", () => {
        btn.style.transform = "scale(1)";
    });

});

// -------------------------------
// Form Validation
// -------------------------------

const form = document.querySelector("form");

if (form) {

    form.addEventListener("submit", (e) => {

        const country = document.querySelector("input[name='country']");
        const year = document.querySelector("input[name='year']");

        if (country && country.value.trim() === "") {
            alert("Please enter a country name!");
            e.preventDefault();
        }

        if (year && year.value < 2023) {
            alert("Enter a future year!");
            e.preventDefault();
        }

    });

}

// -------------------------------
// Animated Population Counter
// -------------------------------

const counter = document.getElementById("population-counter");

if (counter) {

    let target = parseInt(counter.innerText);

    let count = 0;

    let speed = target / 100;

    const updateCounter = () => {

        if (count < target) {

            count += speed;

            counter.innerText = Math.floor(count).toLocaleString();

            requestAnimationFrame(updateCounter);

        } else {

            counter.innerText = target.toLocaleString();
        }

    };

    updateCounter();
}

// -------------------------------
// 🌙 Dark Mode Toggle
// -------------------------------

function initThemeToggle() {
    const themeToggle = document.getElementById("theme-toggle-btn");
    if (!themeToggle) return;

    // Check saved preference or system preference
    const savedTheme = localStorage.getItem("poplab-theme");
    if (savedTheme) {
        document.documentElement.setAttribute("data-theme", savedTheme);
    }
    // Default is light (no data-theme attribute needed)

    themeToggle.addEventListener("click", () => {
        const currentTheme = document.documentElement.getAttribute("data-theme");
        const newTheme = currentTheme === "dark" ? "light" : "dark";

        if (newTheme === "light") {
            document.documentElement.removeAttribute("data-theme");
        } else {
            document.documentElement.setAttribute("data-theme", "dark");
        }

        localStorage.setItem("poplab-theme", newTheme);

        // If charts exist, update their colors
        updateChartColors();
    });
}

// Update chart.js colors on theme switch
function updateChartColors() {
    const isDark = document.documentElement.getAttribute("data-theme") === "dark";
    const textColor = isDark ? "#cbd5e1" : "#475569";
    const gridColor = isDark ? "rgba(255,255,255,0.06)" : "rgba(0,0,0,0.06)";

    if (typeof Chart !== "undefined") {
        Chart.helpers.each(Chart.instances, (chart) => {
            if (chart.options.scales) {
                if (chart.options.scales.x) {
                    chart.options.scales.x.ticks.color = textColor;
                    if (chart.options.scales.x.grid) chart.options.scales.x.grid.color = gridColor;
                }
                if (chart.options.scales.y) {
                    chart.options.scales.y.ticks.color = textColor;
                    if (chart.options.scales.y.grid) chart.options.scales.y.grid.color = gridColor;
                }
            }
            if (chart.options.plugins && chart.options.plugins.legend) {
                chart.options.plugins.legend.labels.color = textColor;
            }
            chart.update();
        });
    }
}

// Restore theme immediately on page load (before DOMContentLoaded)
(function () {
    const saved = localStorage.getItem("poplab-theme");
    if (saved === "dark") {
        document.documentElement.setAttribute("data-theme", "dark");
    }
})();

document.addEventListener("DOMContentLoaded", initThemeToggle);