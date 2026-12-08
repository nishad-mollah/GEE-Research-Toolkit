from datetime import date

def date_window(start, end):
    first = date.fromisoformat(start)
    last = date.fromisoformat(end)
    if first >= last:
        raise ValueError("The exclusive end must follow the start")
    return first.isoformat(), last.isoformat()

if __name__ == "__main__":
    print("Synthetic date window [start, end):", date_window("2000-01-01", "2000-02-01"))
