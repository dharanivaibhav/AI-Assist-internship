"use strict";

/**
 * Daily Task Manager in JavaScript (Node.js) - Task 16.
 *
 * Converted from `task_manager.py` with equivalent behavior for viewing,
 * adding, completing, deleting tasks, and exiting via a CLI menu.
 */

const fs = require("node:fs");
const readline = require("node:readline");

class TaskManagerError extends Error {
  constructor(message) {
    super(message);
    this.name = "TaskManagerError";
  }
}

function createInitialTasks() {
  return [];
}

function addTask(tasks, title) {
  if (typeof title !== "string" || title.trim().length === 0) {
    throw new TaskManagerError("Task name cannot be empty.");
  }

  const maxId = tasks.reduce((maxVal, task) => Math.max(maxVal, task.id), 0);
  const task = {
    id: maxId + 1,
    title: title.trim(),
    completed: false,
  };
  tasks.push(task);
  return { ...task };
}

function formatTasks(tasks) {
  if (tasks.length === 0) {
    return ["No tasks available."];
  }

  return tasks.map((task, index) => {
    const status = task.completed ? "DONE" : "TODO";
    return `${index + 1}. [${status}] #${task.id} ${task.title}`;
  });
}

function parseTaskNumber(rawValue, totalTasks) {
  const cleaned = typeof rawValue === "string" ? rawValue.trim() : "";
  if (cleaned.length === 0) {
    throw new TaskManagerError("Task number cannot be empty.");
  }

  if (!/^-?\d+$/.test(cleaned)) {
    throw new TaskManagerError(
      `Invalid task number '${rawValue}'. Enter a whole number.`
    );
  }

  const number = Number.parseInt(cleaned, 10);
  if (number < 1 || number > totalTasks) {
    throw new TaskManagerError(
      `Task number ${number} is out of range (1-${totalTasks}).`
    );
  }
  return number - 1;
}

function completeTask(tasks, rawNumber) {
  if (tasks.length === 0) {
    throw new TaskManagerError("No tasks to mark as completed.");
  }
  const idx = parseTaskNumber(rawNumber, tasks.length);
  tasks[idx].completed = true;
  return { ...tasks[idx] };
}

function deleteTask(tasks, rawNumber) {
  if (tasks.length === 0) {
    throw new TaskManagerError("No tasks to delete.");
  }
  const idx = parseTaskNumber(rawNumber, tasks.length);
  const removed = tasks.splice(idx, 1)[0];
  return { ...removed };
}

function printMenu(emit) {
  emit("\n--- Daily Task Manager (JavaScript) ---");
  emit("1. View tasks");
  emit("2. Add task");
  emit("3. Mark task as completed");
  emit("4. Delete task");
  emit("5. Exit");
}

async function runSession(readInput, emit = console.log, tasks = null) {
  const taskList = tasks === null ? createInitialTasks() : tasks;

  while (true) {
    printMenu(emit);
    let choice;
    try {
      const rawChoice = await readInput("Choose an option (1-5): ");
      if (rawChoice === null) {
        emit("End of input reached. Exiting.");
        break;
      }
      choice = rawChoice.trim();
    } catch {
      emit("End of input reached. Exiting.");
      break;
    }

    if (choice === "1") {
      for (const line of formatTasks(taskList)) {
        emit(line);
      }
    } else if (choice === "2") {
      try {
        const title = await readInput("Enter task name: ");
        if (title === null) {
          emit("End of input reached. Exiting.");
          break;
        }
        const created = addTask(taskList, title);
        emit(`Added task #${created.id}: ${created.title}`);
      } catch (error) {
        if (error instanceof TaskManagerError) {
          emit(`Error: ${error.message}`);
        } else {
          throw error;
        }
      }
    } else if (choice === "3") {
      if (taskList.length === 0) {
        emit("Error: No tasks to mark as completed.");
        continue;
      }
      try {
        const rawNum = await readInput("Enter task number to complete: ");
        if (rawNum === null) {
          emit("End of input reached. Exiting.");
          break;
        }
        const updated = completeTask(taskList, rawNum);
        emit(`Completed task #${updated.id}: ${updated.title}`);
      } catch (error) {
        if (error instanceof TaskManagerError) {
          emit(`Error: ${error.message}`);
        } else {
          throw error;
        }
      }
    } else if (choice === "4") {
      if (taskList.length === 0) {
        emit("Error: No tasks to delete.");
        continue;
      }
      try {
        const rawNum = await readInput("Enter task number to delete: ");
        if (rawNum === null) {
          emit("End of input reached. Exiting.");
          break;
        }
        const removed = deleteTask(taskList, rawNum);
        emit(`Deleted task #${removed.id}: ${removed.title}`);
      } catch (error) {
        if (error instanceof TaskManagerError) {
          emit(`Error: ${error.message}`);
        } else {
          throw error;
        }
      }
    } else if (choice === "5") {
      emit("Exiting Daily Task Manager. Goodbye!");
      break;
    } else {
      emit(`Invalid choice '${choice}'. Please enter a number from 1 to 5.`);
    }
  }

  return taskList;
}

if (require.main === module) {
  if (!process.stdin.isTTY) {
    const raw = fs.readFileSync(0, "utf-8");
    const lines = raw.split(/\r?\n/);
    if (lines.length > 0 && lines[lines.length - 1] === "") {
      lines.pop();
    }
    let cursor = 0;
    const scriptedReader = async (prompt) => {
      if (cursor >= lines.length) {
        return null;
      }
      const value = lines[cursor++];
      console.log(`${prompt}${value}`);
      return value;
    };
    runSession(scriptedReader);
  } else {
    const rl = readline.createInterface({
      input: process.stdin,
      output: process.stdout,
    });
    const interactiveReader = (prompt) =>
      new Promise((resolve) => rl.question(prompt, resolve));

    runSession(interactiveReader).finally(() => rl.close());
  }
}

module.exports = {
  TaskManagerError,
  addTask,
  completeTask,
  createInitialTasks,
  deleteTask,
  formatTasks,
  parseTaskNumber,
  runSession,
};
