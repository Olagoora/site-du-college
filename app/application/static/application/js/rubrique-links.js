"use strict";
document
    .querySelectorAll(".content-item[data-lien]")
    .forEach((card) => {
    const link = card.dataset.lien;
    if (!link) {
        return;
    }
    card.addEventListener("click", (event) => {
        const target = event.target;
        if (target instanceof Element &&
            target.closest("a, button, form, input, select, textarea, [contenteditable='true']")) {
            return;
        }
        window.location.assign(link);
    });
    card.addEventListener("keydown", (event) => {
        if (event.target !== card || (event.key !== "Enter" && event.key !== " ")) {
            return;
        }
        event.preventDefault();
        window.location.assign(link);
    });
});
