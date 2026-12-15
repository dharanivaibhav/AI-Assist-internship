# Agent Review Notes (Task 13)

This note records an honest assessment of the actual agent-assisted workflow used to plan, build, and test `Task_13_Build_A_Full_Feature_With_Agent`.

---

## 1. What Worked Well
- **Plan-First Structure:** Writing [`agent_plan.md`](./agent_plan.md) before coding clarified the exact methods (`add_task`, `view_tasks`, `search_tasks`, `filter_tasks`), allowed filter values, and edge cases up front.
- **Zero-Dependency Portability:** Keeping the implementation on Python's standard library (`unittest` + `typing`) allowed immediate execution without external installs.
- **Unified Search & Filter Pipeline:** Routing `search_tasks(keyword, status_filter)` through `filter_tasks(status_filter)` kept the code concise and avoided duplicate filtering loops.

## 2. Issues & Edge Cases Considered
- **Boolean-as-Int Pitfall:** Python treats `True` as an instance of `int`, which could accidentally match task ID `1` unless explicitly checked in `complete_task`.
- **Empty Search Expectation:** Without an explicit rule in the plan, an empty string `""` could be ambiguous (return nothing vs. return all). Specifying this upfront in `agent_plan.md` ensured consistent behavior and test coverage.
- **No Unnecessary Interactive Prompt Blocking Automation:** Using a deterministic `run_demo()` entrypoint instead of blocking `input()` loops allows both automated verification and clean CLI output.

## 3. Corrections & Verification Applied
- Added explicit `isinstance(task_id, bool)` rejection in `complete_task`.
- Added defensive dictionary copying (`dict(...)`) across all read/write returns.
- Ran `python -B -m unittest discover -s tests -v` (7 / 7 tests passed in `0.001s`) and `python -B main.py` (executed cleanly with expected output).

## 4. Final Review
All requirements in `agent_plan.md` are satisfied, tested, and documented accurately without overstating unperformed steps.

## 5. What I Would Do Differently Next Time
- Add an optional interactive CLI flag (`--interactive`) alongside the default demo runner so users can also type live search/filter queries from the terminal without breaking automated runs.
- Add optional JSON file persistence (`tasks.json`) if tasks need to survive across separate script runs.
