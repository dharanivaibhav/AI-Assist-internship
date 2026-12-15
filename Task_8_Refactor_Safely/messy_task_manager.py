# messy_task_manager.py - Deliberately unstructured Daily Task Manager (~150 lines)
# Used as the "before refactoring" baseline for Task 8.

db = []
c = 0


def do_task_stuff(mode, a=None, b=None, c_id=None, d_val=None):
    global c
    if mode == "add":
        if a is None or not isinstance(a, str) or len(a.strip()) == 0:
            raise ValueError("bad title")
        t = a.strip()
        if b is None:
            p = "medium"
        else:
            if not isinstance(b, str):
                raise ValueError("bad priority")
            p = b.strip().lower()
            if p != "low" and p != "medium" and p != "high":
                raise ValueError("bad priority")
        if d_val is not None and not isinstance(d_val, str):
            raise ValueError("bad category")
        cat = "general" if d_val is None or len(d_val.strip()) == 0 else d_val.strip().lower()
        c = c + 1
        x = {}
        x["id"] = c
        x["title"] = t
        x["priority"] = p
        x["category"] = cat
        x["done"] = False
        db.append(x)
        return x
    elif mode == "done":
        if c_id is None or not isinstance(c_id, int) or isinstance(c_id, bool) or c_id <= 0:
            raise ValueError("bad id")
        f = None
        for i in range(len(db)):
            if db[i]["id"] == c_id:
                f = db[i]
                break
        if f is None:
            raise ValueError("not found")
        f["done"] = True
        return f
    elif mode == "del":
        if c_id is None or not isinstance(c_id, int) or isinstance(c_id, bool) or c_id <= 0:
            raise ValueError("bad id")
        idx = -1
        for i in range(len(db)):
            if db[i]["id"] == c_id:
                idx = i
                break
        if idx == -1:
            raise ValueError("not found")
        rem = db.pop(idx)
        return rem
    elif mode == "update_priority":
        if c_id is None or not isinstance(c_id, int) or isinstance(c_id, bool) or c_id <= 0:
            raise ValueError("bad id")
        if b is None or not isinstance(b, str):
            raise ValueError("bad priority")
        p = b.strip().lower()
        if p != "low" and p != "medium" and p != "high":
            raise ValueError("bad priority")
        f = None
        for i in range(len(db)):
            if db[i]["id"] == c_id:
                f = db[i]
                break
        if f is None:
            raise ValueError("not found")
        f["priority"] = p
        return f
    elif mode == "list":
        res = []
        if b is not None:
            if not isinstance(b, str):
                raise ValueError("bad priority")
            p = b.strip().lower()
            if p != "low" and p != "medium" and p != "high":
                raise ValueError("bad priority")
            for item in db:
                if item["priority"] == p:
                    res.append(dict(item))
        else:
            for item in db:
                res.append(dict(item))
        return res
    elif mode == "pending":
        res = []
        for item in db:
            if item["done"] == False:
                res.append(dict(item))
        return res
    elif mode == "summary":
        tot = 0
        dn = 0
        pd = 0
        hi = 0
        md = 0
        lw = 0
        for item in db:
            tot = tot + 1
            if item["done"]:
                dn = dn + 1
            else:
                pd = pd + 1
            if item["priority"] == "high":
                hi = hi + 1
            elif item["priority"] == "medium":
                md = md + 1
            elif item["priority"] == "low":
                lw = lw + 1
        out = {"total": tot, "completed": dn, "pending": pd, "by_priority": {"high": hi, "medium": md, "low": lw}}
        return out
    elif mode == "clear":
        db.clear()
        c = 0
        return []
    else:
        raise ValueError("unknown mode")


def add_task(title, priority="medium", category="general"):
    return do_task_stuff("add", a=title, b=priority, d_val=category)


def complete_task(task_id):
    return do_task_stuff("done", c_id=task_id)


def delete_task(task_id):
    return do_task_stuff("del", c_id=task_id)


def update_task_priority(task_id, new_priority):
    return do_task_stuff("update_priority", b=new_priority, c_id=task_id)


def list_tasks(priority=None):
    return do_task_stuff("list", b=priority)


def get_pending_tasks():
    return do_task_stuff("pending")


def get_daily_summary():
    return do_task_stuff("summary")


def clear_tasks():
    return do_task_stuff("clear")


def show_all():
    lst = list_tasks()
    if len(lst) == 0:
        print("No tasks for today.")
        return
    for x in lst:
        st = "DONE" if x["done"] else "TODO"
        print(f"[{st}] #{x['id']} ({x['priority'].upper()}) [{x['category']}] {x['title']}")


if __name__ == "__main__":
    clear_tasks()
    add_task("Review pull request", "high", "work")
    add_task("Buy groceries", "low", "personal")
    add_task("Write unit tests", "medium", "work")
    complete_task(1)
    print("=== Daily Tasks (Messy Version) ===")
    show_all()
    print("Summary:", get_daily_summary())
