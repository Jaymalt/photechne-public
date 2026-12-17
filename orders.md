# All six schedules

Each row starts at noon. Add each test’s duration to the previous finish time. The sum of the three finish times, measured in minutes from noon, is the total time the samples wait for results.

| Order | Finish times in run order (min) | C ready | Total wait (min) | By 12:30? |
| --- | --- | --- | ---: | --- |
| ABC | 10, 30, 60 | 1:00 | 100 | No |
| ACB | 10, 40, 60 | 12:40 | 110 | No |
| BAC | 20, 30, 60 | 1:00 | 110 | No |
| BCA | 20, 50, 60 | 12:50 | 130 | No |
| CAB | 30, 40, 60 | 12:30 | 130 | Yes |
| CBA | 30, 50, 60 | 12:30 | 140 | Yes |

Divide total wait by three for the average. CAB wins among the two feasible schedules.

## Try a later pickup

Download [check.py](check.py) and run `python3 check.py` with Python 3.8 or later. No packages are required. Change `deadline` to 40 and rerun. ACB becomes feasible and saves 20 total minutes relative to CAB. Set it to 25 to see what happens when every order misses pickup.

![ACB finishes C at 12:40 and CAB at 12:30. Both meet the later pickup.](brand/later.svg)

[Watch both schedules with the 12:40 deadline](brand/later.gif)

[Return to the experiment](README.md)
