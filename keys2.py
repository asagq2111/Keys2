import pandas as pd
from collections import Counter

df = pd.read_csv("data/students.csv", encoding="utf-8-sig")
df["EventIndex"] = pd.to_numeric(df["EventIndex"])
df = df.sort_values(["ProcessInstanceId", "EventIndex"])

routes, transitions = [], []
for _, g in df.groupby("ProcessInstanceId", sort=False):
    acts = g["ActivityName"].tolist()
    routes.append(" > ".join(acts))
    transitions.extend(zip(acts, acts[1:]))

total = len(routes)
for route, n in Counter(routes).most_common():
    print(f"{n:4d}  {n / total:.3f}  {route}")

pd.DataFrame(sorted(set(transitions)),
             columns=["SourceActivity", "TargetActivity"]) \
  .to_csv("student_transitions.csv", index=False, encoding="utf-8")