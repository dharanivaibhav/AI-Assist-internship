# SAMPLE LEGACY-STYLE PYTHON MODULE (Educational Simulation - Task 24)
# Note: This is a synthetic legacy-style Python module created specifically
# to demonstrate modernisation from older procedural coding practices.

LAST_SUMMARY = {}


def process_student_records(records, dept_filter=None):
    global LAST_SUMMARY
    if records is None:
        return {"count": 0, "average": 0.0, "passed": 0, "failed": 0, "students": []}

    lst = []
    tot = 0.0
    p_cnt = 0
    f_cnt = 0

    for i in range(len(records)):
        r = records[i]
        try:
            nm = r["name"].strip()
            dp = r["department"].strip()
            sc = float(r["score"])
        except:
            continue

        if nm == "" or dp == "":
            continue

        if dept_filter is not None and dp.lower() != dept_filter.strip().lower():
            continue

        if sc >= 50.0:
            st = "PASS"
            p_cnt = p_cnt + 1
        else:
            st = "FAIL"
            f_cnt = f_cnt + 1

        tot = tot + sc
        lst.append({
            "name": nm,
            "department": dp,
            "score": sc,
            "status": st,
        })

    cnt = len(lst)
    avg = round(tot / cnt, 2) if cnt > 0 else 0.0

    res = {
        "count": cnt,
        "average": avg,
        "passed": p_cnt,
        "failed": f_cnt,
        "students": lst,
    }
    LAST_SUMMARY = res
    return res


def format_report(summary):
    if summary is None or summary.get("count", 0) == 0:
        return "No valid student records found."

    lines = []
    lines.append("Summary: %d students | Avg: %.2f | Passed: %d | Failed: %d" % (
        summary["count"],
        summary["average"],
        summary["passed"],
        summary["failed"],
    ))
    for s in summary["students"]:
        lines.append("- %s (%s): %.1f [%s]" % (s["name"], s["department"], s["score"], s["status"]))
    return "\n".join(lines)


if __name__ == "__main__":
    sample = [
        {"name": "Aarav", "department": "CS", "score": 85},
        {"name": "Meera", "department": "CS", "score": 42},
        {"name": "Rohan", "department": "IT", "score": 76},
    ]
    out = process_student_records(sample)
    print(format_report(out))
