% Meridian Logistics FG-FF6FCBF2E0
% MiniZinc solver model; J1..J18 assigned to M1..M6
int: nJobs = 18;
int: nLines = 6;
set of int: JOBS = 1..nJobs;
set of int: LINES = 1..nLines;
array[JOBS,LINES] of int: cost = array2d(JOBS,LINES, [
  7, 1, 10, 8, 8, 12,
  2, 10, 12, 11, 8, 11,
  3, 11, 7, 10, 8, 9,
  11, 2, 13, 11, 7, 13,
  7, 12, 12, 10, 1, 9,
  7, 13, 1, 10, 11, 10,
  13, 3, 7, 13, 11, 10,
  11, 7, 12, 8, 1, 2,
  7, 8, 7, 1, 9, 10,
  3, 7, 12, 13, 9, 13,
  13, 12, 9, 11, 1, 8,
  7, 9, 8, 10, 1, 7,
  12, 9, 1, 8, 9, 10,
  10, 10, 9, 9, 7, 1,
  8, 7, 2, 8, 11, 9,
  7, 8, 13, 1, 13, 11,
  10, 9, 7, 11, 8, 2,
  13, 12, 7, 7, 1, 10
]);
array[JOBS,LINES] of bool: eligible = array2d(JOBS,LINES, [
  true, true, false, true, false, true,
  true, false, true, false, false, true,
  true, false, false, true, false, false,
  false, true, false, false, false, true,
  false, true, false, false, true, false,
  true, true, true, false, false, false,
  false, true, false, false, true, true,
  false, true, true, false, true, true,
  false, false, true, true, true, false,
  true, false, false, false, true, true,
  false, true, false, true, true, false,
  true, false, false, false, true, false,
  false, false, true, true, true, false,
  true, false, false, true, false, true,
  false, true, true, true, false, true,
  true, false, false, true, false, false,
  false, false, false, false, true, true,
  true, false, true, false, true, true
]);
array[JOBS] of var LINES: assigned;
constraint forall(j in JOBS)(eligible[j,assigned[j]]);
constraint forall(m in LINES)(sum(j in JOBS)(bool2int(assigned[j] = m)) <= 4);
constraint sum(j in JOBS)(bool2int(assigned[j] = 1)) = 3;
% Section E is guidance only. Section G overrides F: J18 may use M5.
constraint assigned[15] != assigned[8];
constraint assigned[6] != assigned[9];
constraint assigned[12] != assigned[8];
constraint assigned[17] != assigned[3];
constraint assigned[11] != assigned[13];
constraint assigned[12] < assigned[14];
constraint assigned[3] < assigned[6];
constraint assigned[1] < assigned[13];
constraint assigned[10] < assigned[17];
var int: objective = sum(j in JOBS)(cost[j,assigned[j]]);
solve minimize objective;
output ["FG-FF6FCBF2E0\n", "objective=", show(objective), "\n"] ++ ["J" ++ show(j) ++ "=M" ++ show(assigned[j]) ++ "\n" | j in JOBS];
