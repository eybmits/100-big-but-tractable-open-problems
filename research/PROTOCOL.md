[Report archive](README.md) · [Problem index](../README.md) · [Research methods](../RESEARCH.md)

# Manually started research sessions

We choose the problem, the claim to test and the time to spend on it. We can return to a candidate, revisit a gap in a published report or start a different problem. Nothing runs on a schedule. Ending a session never starts another one.

## Choose a question

Start from the [problem index](../README.md#all-100-problems) or the [reports](README.md). For an individual investigation, use the [research note template](TEMPLATE.md) to record the question and evidence. Keep earlier reports intact and link follow-up notes to the original result. The [separate investigation of problem 041](quick-041/README.md) is one example.

The numbered series also remains available by explicit request. Its optional timer covers one problem in numerical order, with up to three hours shared by all participants. The commands below apply to this series only.

## Optional timed session

A coordinator gives GPT-6.3 Astra the exact statement, sources, current evidence and one shared deadline. It keeps the solver working on a full answer until time runs out or a complete solution survives an independent check. The time limit includes literature checks, computation, agent work and review. A restart preserves the deadline. Elapsed time includes any interruptions and does not measure CPU hours or billed model time.

1. **Check the target.** Read the original statement and current primary sources. Test whether a new proof actually covers the requested hypotheses. Credit an existing solution to its authors.
2. **Pursue a complete argument.** Assign the proof search and counterexample search independently. Try exact computations when they can falsify a step or certify a finite case. Keep a record of each approach, the evidence and the reason to continue or abandon it.
3. **Attack the strongest claim.** Give a fresh Astra reviewer the precise statement and proposed argument. Check each inference, boundary case, citation, numerical guarantee and assumption. Address objections and repeat as time allows. A finite search settles an infinite family only when a proved reduction covers all cases.
4. **Stop the search.** End early only for a complete resolution that passes the independent check. Otherwise use the remaining time on alternative approaches, repairs and tests. At the deadline, stop agents and computations. Use the resulting evidence to write the report. Leave Lean formalization for a separate pass.

## What gets published

| Outcome | Evidence | Tracker |
| --- | --- | --- |
| Open | Attempt log, failures, remaining obstruction and next test | Retain unresolved status |
| Partial | Exact scope of a lemma, bound, example or finite calculation | Retain unresolved status |
| Candidate | Full proposed argument with the unchecked step identified | Review pending |
| Proved, Disproved or Solved | Complete argument, attribution and independent review record | Link the full proof and queue for Lean |
| Interrupted | Actual work completed and the specific reason the session ended | No new resolution |

Each session includes a short **PDF**, a Markdown report, a technical notebook and a machine-readable record under `research/NNN/`. The notebook should preserve mathematical arguments, reproducible code, inputs, seeds, bounds, negative results and references. Publish concise evidence and conclusions. Keep private prompts, credentials, scratch files and internal conversations out of the archive.

A project review is an independent check of the argument inside this project. External acceptance, peer review and Lean verification are separate claims and need their own evidence. The report distinguishes prior work from new results.

## Operating the session

GitHub Actions checks published material. Research starts only when someone explicitly runs the session commands. Run the following commands at the repository root with Python 3.10 or later. Rendering uses [ReportLab and pypdf](../scripts/requirements-report.txt) and either macOS system fonts or DejaVu Sans and Serif.

### Start or recover

Sync `main` by fast-forward and check any unpublished work before starting. The coordinator is the sole writer of the session record.

```sh
python3 scripts/daily.py status
python3 scripts/daily.py start
python3 scripts/daily.py clock
```

`READY` selects the next ID. `start` creates an ignored draft in `.daily/NNN/` and records a UTC deadline. During `SOLVE`, the same command returns the existing deadline. `REPORT` means the research window is closed. `DONE_TODAY` and `COMPLETE` prevent additional attempts. There is no need to make up missed days.

### Starting the next session early

If the user explicitly requests the next problem after today's report is published and the three-hour window crosses Berlin midnight, the coordinator can use `python3 scripts/daily.py start --early`. This reserves tomorrow's slot. The report shows the scheduled date and the actual start and end times. Recovery keeps the original deadline.

If a session assigned to today began yesterday, an explicit request to start today can use `python3 scripts/daily.py start --after-early` once the previous report is published. This records the actual date, flags the extra session, and leaves tomorrow's slot available. Plain `start` never selects this option.

### Preserve evidence while working

Use `log` for each substantive approach and at least every 15 minutes. Keep detailed calculations in the draft’s `notes.md`. Use `run` for time-consuming computational experiments. It stops the child process group at the deadline. The coordinator monitors the clock and stops all model workers separately.

```sh
python3 scripts/daily.py log "Approach and assumptions" "Evidence, failure or remaining gap"
python3 scripts/daily.py run -- python3 .daily/NNN/experiment.py
```

Replace NNN with the selected ID. The command above illustrates the calling convention. Store only reviewed, reproducible supporting files in the public session folder.

### Close and publish

Fill the draft’s `summary.json` with plain text for the precise question, finding, methods, checks and next step. Include source titles and HTTPS links, with the most relevant three first. Choose `Project`, `Literature` or `Both` for origin. Add the separate review record and mark `independent_pass` true only after a successful independent check. A candidate or solution requires a full `proof.md` in the same folder. A technical interruption requires an explanation. Document any lost time honestly.

```sh
python3 scripts/daily.py finish
python3 scripts/daily.py preview
# Inspect the draft PDF and correct the summary if needed.
python3 scripts/daily.py render
python3 scripts/index.py --check
```

The renderer generates the session folder, archive, tracker links and problem page. Inspect every PDF page and the Git diff, then commit the session and push to `main`. Check the remote commit, report links and automated build. If publication fails, recover the same report before advancing. Never force-push or overwrite unrelated work. Resume an expired session from its evidence without granting a fresh research budget.

The numbered series ends at 100. We choose any follow-up from the [Lean queue](README.md#later-lean-pass) separately.
