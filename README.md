# PHOTECHNE

**Experiments in planning, verification and scientific computing.**

Can you spot the flaw in a plan that finishes every job in the same amount of total time as its alternatives? Try this example before you look at the answer.

## One instrument, three tests

A shared lab instrument runs one test at a time. All three samples are ready at noon. Tests run uninterrupted, with no setup time. The courier leaves at **12:30** and needs the result of test C by then.

| Test | Run time | Deadline |
| --- | ---: | --- |
| A | 10 min | Flexible |
| B | 20 min | Flexible |
| C | 30 min | 12:30 |

**Which plan would you put on the lab door?**

![Two schedules from noon to 1 pm. A then B then C misses the courier by 30 minutes. C then A then B meets the deadline.](schedule.svg)

<details>
<summary><strong>Check the answer and the tradeoff</strong></summary>

Both plans finish at 1 pm. Running A first, then B, then C returns results after 10, 30 and 60 minutes. The average wait is 33 minutes and 20 seconds, but C misses the courier.

C takes the entire half hour before pickup. It must go first. Of the two remaining orders, A before B returns the next result 10 minutes earlier without delaying the last one.

**C → A → B** meets the deadline with the shortest average wait among feasible plans. That wait is 43 minutes and 20 seconds. Meeting the deadline costs 10 minutes per sample on average.

</details>

[Check every possible order](orders.md) · [Run the example in Python](check.py) · [Challenge an assumption](https://github.com/Jaymalt/photechne-public/issues/new/choose)

## What would change your answer?

Suppose the courier needs five minutes to pack the result. Even a noon start is too late. A scheduling tool should flag that conflict before recommending an order.

That distinction guides three projects in development.

| Project | Question |
| --- | --- |
| LASER | Which plan meets the constraints, and what would need to change if none can? |
| Crucible | Can a second calculation reproduce the conclusion? |
| AUTOGLYPT | How does the result change when you vary an assumption? |

This example is a standalone teaching exercise. It makes no claim about product performance.

## Bring a case

We’re looking for examples from research, engineering and everyday operations where the choice of metric changes the answer. [Open a public issue](https://github.com/Jaymalt/photechne-public/issues/new/choose) with a few invented numbers, one constraint and the decision you face. Please leave out names, private records and proprietary data.

Watch this repository for new examples or [follow Jesse on GitHub](https://github.com/Jaymalt).
