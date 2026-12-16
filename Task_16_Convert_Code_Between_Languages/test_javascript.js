"use strict";

const assert = require("node:assert/strict");
const fs = require("node:fs");
const path = require("node:path");
const test = require("node:test");

const tm = require("./task_manager");

test("addTask and formatTasks work with trimmed string input", () => {
  const tasks = tm.createInitialTasks();
  assert.deepEqual(tm.formatTasks(tasks), ["No tasks available."]);

  const t1 = tm.addTask(tasks, "  Write JavaScript code  ");
  assert.equal(t1.id, 1);
  assert.equal(t1.title, "Write JavaScript code");
  assert.equal(t1.completed, false);
  assert.deepEqual(tm.formatTasks(tasks), ["1. [TODO] #1 Write JavaScript code"]);
});

test("addTask rejects empty or non-string task names", () => {
  const tasks = tm.createInitialTasks();
  assert.throws(() => tm.addTask(tasks, "   "), tm.TaskManagerError);
  assert.throws(() => tm.addTask(tasks, null), tm.TaskManagerError);
});

test("completeTask and deleteTask update state accurately", () => {
  const tasks = tm.createInitialTasks();
  tm.addTask(tasks, "First");
  tm.addTask(tasks, "Second");

  const completed = tm.completeTask(tasks, "1");
  assert.equal(completed.completed, true);

  const removed = tm.deleteTask(tasks, "2");
  assert.equal(removed.title, "Second");
  assert.equal(tasks.length, 1);
});

test("invalid numeric inputs throw TaskManagerError", () => {
  const tasks = tm.createInitialTasks();
  tm.addTask(tasks, "Only Task");

  for (const badNum of ["", "abc", "0", "-2", "99", "1.5"]) {
    assert.throws(() => tm.completeTask(tasks, badNum), tm.TaskManagerError);
  }
});

test("runSession replays sample_inputs.txt identically to Python", async () => {
  const samplePath = path.join(__dirname, "sample_inputs.txt");
  const lines = fs.readFileSync(samplePath, "utf-8").split(/\r?\n/);
  if (lines[lines.length - 1] === "") {
    lines.pop();
  }
  let idx = 0;
  const outputLog = [];

  const reader = async (prompt) => {
    if (idx >= lines.length) {
      return null;
    }
    const val = lines[idx++];
    outputLog.push(`${prompt}${val}`);
    return val;
  };

  const finalTasks = await tm.runSession(reader, (line) => outputLog.push(line));
  assert.equal(finalTasks.length, 1);
  assert.equal(finalTasks[0].title, "Review Python syntax");
  assert.equal(finalTasks[0].completed, true);

  const joined = outputLog.join("\n");
  assert.match(joined, /Error: Task name cannot be empty\./);
  assert.match(joined, /Invalid choice '9'\./);
  assert.match(joined, /Error: Invalid task number 'abc'\./);
  assert.match(joined, /Error: Task number 99 is out of range \(1-2\)\./);
});
