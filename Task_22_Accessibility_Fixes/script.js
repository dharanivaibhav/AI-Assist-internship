"use strict";

const menuToggle = document.getElementById("menu-toggle");
const primaryNav = document.getElementById("primary-nav");
const topicSelect = document.getElementById("workshop-topic");
const topicButtons = document.querySelectorAll(".select-topic-btn");
const registrationForm = document.getElementById("registration-form");
const nameInput = document.getElementById("student-name");
const emailInput = document.getElementById("student-email");
const formStatus = document.getElementById("form-status");

if (menuToggle && primaryNav) {
  menuToggle.addEventListener("click", () => {
    const isOpen = primaryNav.classList.toggle("open");
    menuToggle.setAttribute("aria-expanded", String(isOpen));
  });

  document.addEventListener("keydown", (event) => {
    if (event.key === "Escape" && primaryNav.classList.contains("open")) {
      primaryNav.classList.remove("open");
      menuToggle.setAttribute("aria-expanded", "false");
      menuToggle.focus();
    }
  });
}

topicButtons.forEach((button) => {
  button.addEventListener("click", () => {
    const topic = button.getAttribute("data-topic");
    if (topic && topicSelect) {
      topicSelect.value = topic;
      nameInput.focus();
    }
  });
});

function showFormMessage(message, type) {
  formStatus.textContent = message;
  formStatus.className = `form-status ${type}`;
}

if (registrationForm) {
  registrationForm.addEventListener("submit", (event) => {
    event.preventDefault();

    const nameValue = nameInput.value.trim();
    const emailValue = emailInput.value.trim();
    const selectedTopic = topicSelect.value;

    if (!nameValue) {
      showFormMessage("Please enter your full name before submitting.", "error");
      nameInput.focus();
      return;
    }

    if (!emailValue || !emailValue.includes("@")) {
      showFormMessage("Please enter a valid email address.", "error");
      emailInput.focus();
      return;
    }

    showFormMessage(
      `Thanks, ${nameValue}! Your sample registration for "${selectedTopic}" is recorded.`,
      "success"
    );
    registrationForm.reset();
  });
}
