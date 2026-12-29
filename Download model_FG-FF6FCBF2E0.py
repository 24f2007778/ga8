"""Meridian Logistics instance FG-FF6FCBF2E0. Exact MILP using SciPy HiGHS."""
import numpy as np
from scipy.optimize import milp, Bounds, LinearConstraint

INSTANCE = "FG-FF6FCBF2E0"
JOBS = [f"J{i}" for i in range(1, 19)]
LINES = [f"M{i}" for i in range(1, 7)]
COST = [
 [7,1,10,8,8,12], [2,10,12,11,8,11], [3,11,7,10,8,9],
 [11,2,13,11,7,13], [7,12,12,10,1,9], [7,13,1,10,11,10],
 [13,3,7,13,11,10], [11,7,12,8,1,2], [7,8,7,1,9,10],
 [3,7,12,13,9,13], [13,12,9,11,1,8], [7,9,8,10,1,7],
 [12,9,1,8,9,10], [10,10,9,9,7,1], [8,7,2,8,11,9],
 [7,8,13,1,13,11], [10,9,7,11,8,2], [13,12,7,7,1,10],
]
ELIGIBLE = [
 [1,2,4,6], [1,3,6], [1,4], [2,6], [2,5], [1,2,3],
 [2,5,6], [2,3,5,6], [3,4,5], [1,5,6], [2,4,5], [1,5],
 [3,4,5], [1,4,6], [2,3,4,6], [1,4], [5,6], [1,3,5,6],
]
# Section G overrides Section F: J18 is eligible for M5.
SEPARATIONS = [(15,8),(6,9),(12,8),(17,3),(11,13)]
PRECEDENCE = [(12,14),(3,6),(1,13),(10,17)]
N = len(JOBS)*len(LINES)
def idx(j,m): return (j-1)*6+(m-1)
rows=[]; lo=[]; hi=[]
def add(terms, lower=-np.inf, upper=np.inf):
    row=np.zeros(N)
    for j,m,coef in terms: row[idx(j,m)] += coef
    rows.append(row); lo.append(lower); hi.append(upper)
# Exactly one line for every job.
for j in range(1,19): add([(j,m,1) for m in range(1,7)],1,1)
# At most four jobs per line, except M1 exactly three.
for m in range(1,7): add([(j,m,1) for j in range(1,19)],3 if m==1 else 0,3 if m==1 else 4)
# Separated jobs cannot share any line.
for a,b in SEPARATIONS:
    for m in range(1,7): add([(a,m,1),(b,m,1)],upper=1)
# Lower tier number means higher priority, strictly.
for a,b in PRECEDENCE:
    add([(a,m,m) for m in range(1,7)]+[(b,m,-m) for m in range(1,7)],upper=-1)
upper=np.array([1 if m in ELIGIBLE[j-1] else 0 for j in range(1,19) for m in range(1,7)])
result=milp(np.array(COST,dtype=float).ravel(),integrality=np.ones(N),bounds=Bounds(np.zeros(N),upper),constraints=LinearConstraint(np.array(rows),np.array(lo),np.array(hi)),options={"time_limit":120,"mip_rel_gap":0})
if result.status != 0: raise RuntimeError(f"Solver did not certify optimality: {result.message}")
x=np.rint(result.x).astype(int).reshape((18,6))
assignment={JOBS[j]:LINES[int(np.argmax(x[j]))] for j in range(18)}
objective=int(sum(COST[j][int(np.argmax(x[j]))] for j in range(18)))
assert all(sum(x[j])==1 for j in range(18))
assert all(sum(x[:,m])==(3 if m==0 else sum(x[:,m])) and sum(x[:,m])<=4 for m in range(6))
assert all(x[j,m]==0 for j in range(18) for m in range(6) if m+1 not in ELIGIBLE[j])
assert all(np.dot(x[a-1],x[b-1])==0 for a,b in SEPARATIONS)
assert all(np.dot(x[a-1],np.arange(1,7))<np.dot(x[b-1],np.arange(1,7)) for a,b in PRECEDENCE)
assert objective<=29
if __name__ == "__main__":
    import json
    print(json.dumps({"instance":INSTANCE,"assignment":assignment,"objective":objective,"optimality_certified":True},indent=2))
