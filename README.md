![PHOTECHNE · One instrument, three tests. Which order meets the deadline?](brand/hero.jpg)

# PHOTECHNE · Scheduling optimization in Python

**[Play the two-minute scheduling challenge →](https://jaymalt.github.io/photechne-public/)**

No installation or sign-in required. Change a test duration, predict the best order and compare all six. [Discuss your strategy](https://github.com/Jaymalt/photechne-public/discussions/1) or [share a calculation](https://github.com/Jaymalt/photechne-public/issues/new?template=result.yml) on GitHub. Both are optional and public.

**Which lab test should run first?** Compare all six schedules for one instrument and see why minimizing average wait can miss a deadline.

[Try it by hand](#one-instrument-three-tests) · [Run Python](#run-the-example) · [Share a case](https://github.com/Jaymalt/photechne-public/issues/new?template=case.yml)

## One instrument, three tests

A shared lab instrument runs one test at a time. All three samples are ready at noon. Tests run uninterrupted, with no setup time. The courier leaves at **12:30** and needs the result of test C by then.

| Test | Run time | Deadline |
| --- | ---: | --- |
| A | 10 min | Flexible |
| B | 20 min | Flexible |
| C | 30 min | 12:30 |

**Which plan would you put on the lab door?**

![Two schedules from noon to 1 pm. A then B then C misses the courier by 30 minutes. C then A then B meets the deadline.](schedule.svg)

[Watch the clock advance to the 12:30 pickup](brand/schedule.gif) · [Compare a later pickup](orders.md#try-a-later-pickup)

<details>
<summary><strong>Check the answer and the tradeoff</strong></summary>

Both plans finish at 1 pm. Running A first, then B, then C returns results after 10, 30 and 60 minutes. The average wait is 33 minutes and 20 seconds, but C misses the courier.

C takes the entire half hour before pickup. It must go first. Of the two remaining orders, A before B returns the next result 10 minutes earlier without delaying the last one.

**C → A → B** meets the deadline with the shortest average wait among feasible plans. That wait is 43 minutes and 20 seconds. Meeting the deadline costs 10 minutes per sample on average.

</details>

[Check every possible order](orders.md) · [View the Python source](check.py) · [Challenge an assumption](https://github.com/Jaymalt/photechne-public/issues/new?template=case.yml)

## Run the example

With Git and Python 3.8+ installed, run these commands in a terminal. No extra packages or account required.

```sh
git clone https://github.com/Jaymalt/photechne-public.git
cd photechne-public
python3 check.py
```

The final line should read `Best feasible order: CAB`. On a phone? [Check the six rows without installing anything](orders.md).

### What if pickup moves to 12:40?

Change `deadline = 30` to `deadline = 40` in [check.py](check.py) and run it again. Predict which test can move ahead of C before you [check the answer](orders.md#try-a-later-pickup).

### Try your own schedule

Change one or more test durations in `duration` or on paper. Keep C as the only test with a deadline. Add the three finish times measured from noon. Which order gives the smallest sum while meeting the deadline?

[Share your result and reasoning](https://github.com/Jaymalt/photechne-public/issues/new?template=result.yml) using invented times. Reporting is optional and public. We use these reports to improve the example and count distinct participants. The script runs locally without sending data.

[Report a calculation or reproduction problem](https://github.com/Jaymalt/photechne-public/issues/new?template=check.yml)

## What would change your answer?

Suppose the courier needs five minutes to pack the result. Even a noon start is too late. A scheduling tool should flag that conflict before recommending an order.

That distinction guides three projects in development.

![LASER, Crucible and AUTOGLYPT](brand/family.svg)

| Project | Question |
| --- | --- |
| LASER | Which plan meets the constraints, and what would need to change if none can? |
| Crucible | Can a second calculation reproduce the conclusion? |
| AUTOGLYPT | How does the result change when you vary an assumption? |

This example is a standalone teaching exercise. It makes no claim about product performance.

## Bring a case

We’re looking for examples from research, engineering and everyday operations where the choice of metric changes the answer. [Open a public issue](https://github.com/Jaymalt/photechne-public/issues/new?template=case.yml) with a few invented numbers, one constraint and the decision you face. Please leave out names, private records and proprietary data.

Watch this repository for new examples or [follow Jesse on GitHub](https://github.com/Jaymalt).

[PHOTECHNE visual identity and media kit](brand/README.md)
