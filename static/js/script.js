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

        const country = document.querySelector("input[name='country']").value;
        const year = document.querySelector("input[name='year']").value;

        if (country.trim() === "") {

            alert("Please enter a country name!");
            e.preventDefault();
        }

        if (year < 2023) {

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

const darkBtn = document.getElementById("dark-mode-btn");

if (darkBtn) {

    darkBtn.addEventListener("click", () => {

        document.body.classList.toggle("dark-mode");

    });

}