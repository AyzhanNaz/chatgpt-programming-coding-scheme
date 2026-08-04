# Worked example

**These two files are a constructed illustration, not study data.** No student produced this
session. The `student_id` is `EX01` rather than an `S###` surrogate precisely so that the files
cannot be mistaken for an export from the coded corpus. The coded sequences underlying the
published analyses are not released — see *Scope* in the top-level `README.md`.

The example exists to answer one question that prose cannot: *what does the output of this
procedure actually look like?* A reader can see the granularity, the column structure, and how
the state-dependent codes resolve in a concrete run.

## What the example is calibrated to show

**Granularity.** Twelve episodes across four hours and twenty-five minutes, a mean of roughly
22 minutes per episode. This is deliberate. The unit of coding is the sustained activity episode
(`CODING_MANUAL.md` §1), and in the study the mean was 10.98 episodes per student across a task
of four to six academic hours. An example showing a dozen episodes in twenty minutes would
illustrate an event-level scheme, which this is not, and would mislead anyone trying to apply it.

**The state-dependent distinctions.** Segment 3 is `CP` — new functionality with no preceding
failure. Segment 8 is `DP` — identical keystrokes, but following a failed execution. Segment 7
is `CPC` rather than `CP` because the inserted text originated in a ChatGPT response. Segment 4
is `RCM` and segment 5 is `PCM`: the same console text, distinguished by whether it is being read
in the IDE or has appeared in the ChatGPT input field. These four rows are the ones worth
studying; they are where reimplementations of the scheme most often diverge (§5.2).

**Episode-level compression.** Segments 5 and 9 carry five query-level rows between them in
`sample_cognitive_queries.csv` — 2.5 submissions per query episode, matching the ratio observed
in the study (799 submissions across 323 query-submitting episodes). Query-level coding runs at a
finer grain than activity coding, and the join key is `student_id` + `segment_index`.

**Codes not exercised here.** `FC` and `IO` do not appear. Both are conditional on events that
did not occur in this session: a visible platform failure for `FC`, and 240 seconds of
uninterrupted inactivity for `IO`. Their boundary rules are in
`tables/02_operational_indicators.csv` and §5.5 of the manual.

## Columns

`start_time` / `end_time` / `duration_s` / `activity_observed` are present in this example only,
for readability. The schema used for the study's own export carries `start_time_s` and
`end_time_s` alone; observed activity is what the coder reads from the recording, not a field
that is stored.
