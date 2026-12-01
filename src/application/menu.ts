document.addEventListener("DOMContentLoaded", (): void => {
    const toggles: NodeListOf<HTMLButtonElement> =
        document.querySelectorAll<HTMLButtonElement>(".menu-toggle");

    toggles.forEach((toggle: HTMLButtonElement): void => {
        toggle.addEventListener("click", (): void => {
            const submenuId: string | null = toggle.getAttribute("aria-controls");
            const submenu: HTMLElement | null = submenuId
                ? document.getElementById(submenuId)
                : null;

            if (!submenu) {
                return;
            }

            const isOpen: boolean = toggle.classList.contains("is-open");

            toggle.classList.toggle("is-open", !isOpen);
            toggle.classList.toggle("is-closed", isOpen);

            toggle.setAttribute("aria-expanded", String(!isOpen));

            submenu.classList.toggle("is-open", !isOpen);
            submenu.setAttribute("aria-hidden", String(isOpen));

            const icon: Element | null =
                toggle.querySelector(".menu-toggle-icon");

            if (icon) {
                icon.textContent = isOpen ? "+" : "−";
            }
        });
    });
    
});
