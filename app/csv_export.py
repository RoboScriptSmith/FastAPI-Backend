import csv, io

def tasks_to_csv(tasks: list[dict]) -> str:
    buf = io.StringIO()
    writer = csv.DictWriter(buf, fieldnames=['id', 'title', 'status', 'priority'], extrasaction='ignore')
    writer.writeheader()
    for row in tasks:
        writer.writerow(row)
    return buf.getvalue()
