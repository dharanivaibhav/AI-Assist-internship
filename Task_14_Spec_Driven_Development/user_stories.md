# User Stories & Acceptance Criteria (Task 14)

## US-1: Add a Task
- **Story:** As a student, I want to add a task with a title and optional description so I can track upcoming coursework.
- **Acceptance Criteria:**
  - Given a valid `title` (1–120 chars), the system creates a task with a unique `task_id`, default `status="pending"`, and ISO `created_date`.
  - Given an empty title or title > 120 chars, the system raises `ValidationError`.

## US-2: View All Tasks
- **Story:** As a student, I want to view all tasks so I can see everything on my study schedule.
- **Acceptance Criteria:**
  - Returns a list of all tasks ordered by `task_id`, each containing `task_id`, `title`, `description`, `status`, and `created_date`.
  - Returns an empty list `[]` when no tasks exist.

## US-3: Update a Task
- **Story:** As a student, I want to update a task's title, description, or status so I can keep progress accurate.
- **Acceptance Criteria:**
  - Updating only `status` (e.g., to `"completed"`) preserves existing `title` and `description`.
  - Supplying an invalid status (e.g., `"cancelled"`) raises `ValidationError`.
  - Supplying a non-existent `task_id` raises `TaskNotFoundError`.

## US-4: Delete a Task
- **Story:** As a student, I want to delete a task I no longer need so my list stays uncluttered.
- **Acceptance Criteria:**
  - Deletes the matching task and returns the removed record.
  - Subsequent `view_tasks()` does not include the deleted task.
  - Deleting a non-existent `task_id` raises `TaskNotFoundError`.

## US-5: Search for Tasks
- **Story:** As a student, I want to search for tasks by keyword so I can quickly locate relevant assignments.
- **Acceptance Criteria:**
  - Matches partial keywords case-insensitively across both `title` and `description`.
  - Blank search strings (`""` or `"   "`) return all tasks.
  - Non-string search inputs raise `ValidationError`.
