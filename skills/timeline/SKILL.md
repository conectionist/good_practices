---
name: timeline
description: Give a rough timeline of the work in progress or about to start - every step left, who does it, how long it takes, and when it starts and ends, with the user's own steps marked and what could move it. Use it when the user types /timeline, or asks for a rough timeline, schedule or estimate, an ETA, how long something will take, how much is left, when it will be done or ready to merge, or whether it will finish today, even if they don't say "timeline". Reads only; it starts, stops and changes nothing.
argument-hint: "[what to cover]"
---

# Timeline

The user wants to plan their day around this work: when it will be done, and when they are needed.
So the table shows clock times and not only durations, and it is based on what similar steps really
took. An estimate from nowhere looks just as sure as a measured one, and people plan by it.

## Arguments

What the user typed after `/timeline`:

`$ARGUMENTS`

It names what to cover, such as "until the merge" or "phase 2". With nothing given, cover the work
in progress up to its natural end, such as the merge or the hand-over. If nothing is in progress and
the conversation doesn't show what is next, ask what to cover.

## Steps

### 1. See where the work is

- Run `date`. Never guess the time.
- Find out what is done, running and left: the plan or the agreed order of work, the commits on the
  branch with their times (`git log --format='%ad %h %s' --date=format:'%a %H:%M'`), open pull
  requests, CI.
- For something running in the background, use its real start time and what it has visibly finished.
  Don't read a sub-agent's log, which is huge, and don't interrupt it to ask.

A few quick commands are enough. The answer should take seconds, not hold up the work.

### 2. Estimate each step

- **Measure before you guess.** The best guide is the same kind of step earlier in this work: how
  long the last build, review, CI run or round of fixes took. Commit times, pull request times and
  CI's own durations tell you. Then adjust for size, such as a part that is twice as big.
- **Use the time of whoever does the step.** An agent's hour of work is not a person's week. A step
  that waits for a machine takes what the machine takes.
- **Give a range,** with its low end when all goes well and its high end when the usual trouble
  comes. A step with nothing to go by gets a wide range, and the text says it is a guess.
- **Include the steps in between:** checks, waiting for CI, the review, the fixes after it, and what
  the user has to do.
- **The user's steps count too.** Assume a short, plain time for each, such as 10 minutes for a
  choice. Everything after such a step waits for them.

### 3. Work out the times

Let the script add them up. One line for each step: name, who, shortest and longest time in minutes,
and, only when a step does not simply follow the one before it, the numbers of the steps it waits
for (`2`, or `2,3`, or `0` for the start).

```
python3 <this skill's directory>/scripts/chain.py --start 17:34 <<'EOF'
Build the import tools (running, about a third done) | Sub-agent | 60 | 90
Run the tests here | Me | 15 | 20
Wait for CI | CI | 12 | 21 | 1
Choose what to fix | You | 10 | 10 | 2,3
EOF
```

Here CI runs beside the tests, and the choice waits for both.

`--start` is when the first step began, or now if it hasn't. A step called "You" comes out in bold,
with its time marked as assumed. The script prints the table, ready to use.

Then check the result against what you know:

- **A running step** keeps its real start and its whole duration, so say in its name how far it is.
  Otherwise the whole time looks as if it were still to come. If it has already passed its longest
  time, give it a new one.
- **Hours when nothing runs,** such as a computer that is off at night or a user who is away (their
  notes or memory may say): end the day there, and start the rest with a new table and its own
  `--start` the next morning.
- **A cut-off,** such as no deploys after 22:00: if a step surely misses it, move that step to the
  next time it may run. If only the slow end misses it, keep the step, and say in the first sentence
  what has to go well for it to make it.

### 4. Answer

1. **First sentence: when it will be done,** as a range, and what "done" means here. If you gave
   another estimate before, say that this one replaces it, and why if you know.
2. **The table,** as the script printed it. Leave finished steps out.
3. **What could move it:** two to four short points, each with its effect. The user's own steps come
   first when the rest waits for them. Leave out risks that hold for any work.

Keep it to that. The user asked for a rough timeline and not for a report on the work. Then go back
to what you were doing: a timeline is not a reason to stop, or to ask for anything.
