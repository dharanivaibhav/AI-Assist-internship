"use strict";

document.querySelectorAll(".delete-task-form").forEach((form) => {
  form.addEventListener("submit", (event) => {
    const confirmed = window.confirm("Delete this task from your planner?");
    if (!confirmed) {
      event.preventDefault();
    }
  });
});
