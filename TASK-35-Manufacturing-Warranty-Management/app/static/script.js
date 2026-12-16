"use strict";

const toggleBtn = document.getElementById("menu-toggle");
const nav = document.getElementById("sidebar-nav");
if (toggleBtn && nav) {
  toggleBtn.addEventListener("click", () => {
    const open = nav.classList.toggle("open");
    toggleBtn.setAttribute("aria-expanded", String(open));
  });
}
