"use strict";

document.querySelectorAll(".delete-task-form").forEach((form) => {
  form.addEventListener("submit", (event) => {
    const confirmed = window.confirm("Are you sure you want to delete this task?");
    if (!confirmed) {
      event.preventDefault();
    }
  });
});
