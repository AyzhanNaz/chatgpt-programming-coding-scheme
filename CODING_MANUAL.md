# Behavioural Coding Manual

Behavioural coding of screen recordings of undergraduate programming sessions with ChatGPT
available as a permitted tool.

All thresholds in Section 4 are the values actually applied during coding of the present corpus.
They are reported here, in `tables/02_operational_indicators.csv`, and in Table A1 of the article in
identical form; a reuser applying different values will not reproduce the segment counts
reported in the article.

---

## 1. Scope and unit of coding

The unit of coding is the **sustained activity episode**: a continuous period during which the
student is engaged in one identifiable activity type, bounded by an observable shift to a
different activity type. It is not the individual interface event.

This matters for interpretation. A single `CP` episode may contain dozens of edit–run–inspect
operations; the coding renders it as one state. Coders should not subdivide an episode because
it was long, and should not merge two episodes because they were short.

## 2. Materials required

- The screen recording, in a player permitting variable-rate playback and frame-level stepping
- A timing sheet with columns: `student_id`, `segment_index`, `start_time`, `end_time`, `code`
- `tables/01_activity_categories.csv` and `tables/02_operational_indicators.csv` open for reference

## 3. Procedure

1. **First pass — orientation.** Watch the recording at 2× without coding. Note the point at
   which the student first executes code and the point at which the final figure is produced.
   These anchor the stage segmentation later.
2. **Second pass — segmentation.** Mark boundaries only. Do not assign codes yet. A boundary is
   marked wherever the observable activity type changes according to the boundary rules in
   `tables/02_operational_indicators.csv`.
3. **Third pass — code assignment.** Assign exactly one code per segment.
4. **Flagging.** Any segment whose code was not immediately evident is flagged for discussion
   rather than resolved silently.

Coding both passes in a single viewing is discouraged: it produces boundary decisions that are
retrospectively justified by the code the coder has already chosen.

## 4. Thresholds

| Threshold | Value | Applies to |
|---|---|---|
| Inactivity before `IO` is opened | 240 s (4 min) | `IO` |
| Keystroke gap before a `CP` segment closes | 90 s | `CP` |
| Minimum codeable segment duration | 30 s | all codes except `CPC`, `PCM`, `PPC` |
| Playback rate for coding passes | 1.5× (default) | passes 2–3 |

Three qualifications are part of the rules, not commentary on them. A reuser who applies the
four values above without them will produce different counts.

**Minimum duration.** Segments shorter than 30 s are absorbed into the preceding segment.
`CPC`, `PCM`, and `PPC` are exempt: each is bounded by a discrete observable act — a paste into
the editor, the appearance of text in the ChatGPT input field, a submission — and is coded
whenever that act occurs, however brief. Without this exemption the majority of transfer and
submission events would be absorbed into the surrounding `CP` or `RF` episodes and the
query-level analysis would have no episode-level anchor to join to.

**Playback rate.** 1.5× is the default for passes 2 and 3. Coders slow to 1×, and step frames
where necessary, at any point where a boundary or a code is not immediately evident — in
particular at transfer events, which are brief and which the minimum-duration exemption
retains. Pass 1 remains at 2× as specified in Section 3.

**Interaction between the `CP` gap and the `IO` threshold.** The two thresholds differ (90 s and
240 s), so an interval of 90–240 s without keystrokes is long enough to close a `CP` segment but
too short to open `IO`. Such an interval does not itself constitute a codeable segment. The 90 s
gap closes `CP` provisionally; the boundary becomes final only if the next observable activity
is of a different type. Where the student resumes code entry with no intervening activity of
another type, the two segments are merged and coded as a single `CP` episode. Where inactivity
reaches 240 s, `IO` opens and separates them.

It follows that two adjacent segments carrying the same code cannot occur in a correctly coded
sequence, consistent with Section 1: an episode is bounded by a shift to a *different* activity
type. This is checkable in the exported data and should be verified there.

## 5. Decision rules

### 5.1 One code per segment

Where two indicators are simultaneously present, assign the code corresponding to the activity
occupying the larger share of the segment. Where this is not determinable, flag the segment.

### 5.2 State-dependent codes

Three pairs are distinguished by what precedes them, not by what is visible in isolation:

- **CP vs DP.** Identical keystrokes. `CP` if the editing produces new functionality with no
  preceding failure; `DP` if it follows a failed execution or incorrect output.
- **CP vs CPC.** `CPC` if the inserted text originates from a ChatGPT response, whether pasted
  or transcribed. If the origin cannot be established from the recording, code `CP` and flag.
- **RCM vs PCM.** `RCM` while the console message is being read in the IDE; `PCM` once the
  message appears in the ChatGPT input field.

A coder who classifies by appearance alone will not reproduce this scheme.

### 5.3 The ChatGPT input codes

`ANQ`, `PCM`, and `PPC` are distinguished by the **form of what enters the input field**, which
is directly observable and requires no judgement about intention:

| Content of the input field | Code |
|---|---|
| Natural language only | `ANQ` |
| Console or traceback text | `PCM` |
| Python source | `PPC` |

Mixed submissions — a pasted traceback with a natural-language framing — are coded by the
element that occupies the larger share of the submitted text.

### 5.4 Reading vs transfer

`RF` covers reading a response. The moment response text is copied or transcribed toward the
IDE, the segment closes and `CPC` opens. A student who reads, copies, then returns to read
further produces `RF → CPC → RF`, not a single `RF`.

### 5.5 FC vs IO

`FC` requires a **visible** platform failure: a rate-limit notice, a service error, a spinner
that does not resolve, or an absent response. Inactivity with no such indicator is `IO`, whatever
the coder suspects the cause to be.

The two codes are opened on different terms, and the asymmetry is deliberate but has a
consequence that reusers should know in advance. `FC` opens as soon as the platform indicator
appears, with no minimum duration; `IO` opens only after 240 s. A thirty-second wait on an
unresolved spinner is therefore `FC`, while a thirty-second pause with no visible cause is not
coded at all. The scheme consequently registers platform failure readily and unexplained
disengagement only in its extended form, and the ratio between the two codes in any corpus coded
under this manual is partly an artefact of that difference rather than a measurement of how
often each occurred. Analyses that rest on `IO` frequencies or on transitions into `IO` should
report the underlying counts, which will be small.

## 6. Query-level coding

Query-level coding is applied separately and at finer grain than activity coding: one activity
episode may contain several textual submissions, each of which receives its own cognitive code
from `tables/03_cognitive_query_scheme.csv`.

### 6.1 Scope of application in the present study

`tables/03_cognitive_query_scheme.csv` defines seven categories in two measurement types: four
**cognitive inquiry** codes (`IKI`, `SKI`, `MKI`, `DKI`) and three **feedback-related** codes
(`SIC`, `MIC`, `DIC`).

**Only the four cognitive inquiry codes were applied in the present study.** All 799 coded
submissions carry one of these four, and the distribution reported as Table 10 of the article is
therefore complete rather than a subset. The three feedback-related categories are retained in
the scheme because they were developed alongside the inquiry codes and are available for reuse,
but no counts are reported for them and the reliability coefficient in Section 7 was not
computed over them.

A reuser who applies all seven codes will obtain a larger submission total than the 799 reported
here and a correspondingly higher ratio of submissions to episodes than the 2.5 stated in
Section 8, because reactions to a preceding response are then counted as separate submissions
rather than passed over.

### 6.2 Assigning the cognitive inquiry codes

The distinguishing feature across levels is what the query supplies, not what it asks for:

- `SKI` — a request naming a desired output, with no conditions and no reasoning shown
- `MKI` — a request that names components or constraints and asks how they combine
- `DKI` — a request that specifies conditions, states the student's current understanding or
  attempted solution, and asks for a structural or causal explanation
- `IKI` — content unrelated to the assignment

Ambiguous queries are assigned according to the dominant cognitive intention expressed in the
text, and are flagged.

### 6.3 Separating inquiry from feedback (for reuse)

The three feedback codes were not applied here, but the boundary between the two measurement
types is stated so that a reuser adopting all seven can apply them consistently. It is not a
distinction of depth — `MKI` and `MIC` sit at the same level — but of what the submission
responds to:

- An **inquiry** code (`IKI`, `SKI`, `MKI`, `DKI`) applies where the submission opens a topic:
  it does not refer to a preceding ChatGPT response, or refers to one only to set context.
- A **feedback** code (`SIC`, `MIC`, `DIC`) applies where the submission is a reaction to the
  immediately preceding response: it evaluates it, requests continuation of it, asks what part
  of it means, or reports the result of running it.

The level within each type is then assigned on the same three-step logic: no reasoning shown
(`SKI` / `SIC`), components or a specific element named (`MKI` / `MIC`), conditions specified
together with the student's own analysis or an observed outcome (`DKI` / `DIC`).

Under the present study's four-code application, submissions that would receive a feedback code
under the full scheme were coded by their inquiry level instead. Reliability was established
under that application and does not transfer to the seven-code version; a reuser adopting all
seven must re-establish it, as Section 9 requires for any other extension of the scheme.

## 7. Reliability procedure

1. Both coders independently code a randomly selected 20% subset of recordings.
2. Cohen's κ is computed separately for the activity scheme and for the query scheme.
3. Disagreements are resolved through structured discussion until consensus.
4. Resolution decisions that establish a general rule are appended to Section 5 of this manual,
   and the remaining recordings are coded under the amended manual.

Values obtained in the present study: κ = .82 for the activity categories (14 codes); κ = .80
for the cognitive inquiry categories (4 codes). The subset comprised 73 of the 363 recordings.

Two qualifications belong with these figures. First, the second coefficient was computed over
the four cognitive inquiry codes only; the feedback categories were not applied and no
reliability is claimed for them (Section 6.1). Second, the two coefficients are not directly
comparable: chance agreement is higher over 4 categories than over 14, so κ = .80 across four
codes is a weaker demonstration than κ = .82 across fourteen, and the near-equality of the two
values should not be read as equal robustness.

## 8. Known limitations of the scheme

Recorded here so that reusers inherit the constraints along with the instrument.

- **Duration is not carried into the sequential analysis.** A forty-minute and a three-minute
  debugging episode enter transition matrices with equal weight.
- **Within-episode structure is lost.** The ratio of query-level to episode-level counts in the
  present study (799 : 323) indicates roughly 2.5 textual submissions per coded query episode.
- **Brief actions fall below the segmentation threshold.** A momentary return to the task
  specification or a short comparison of two candidate solutions is absorbed into the
  surrounding episode. These are plausibly the actions most associated with reflective
  processing, so reflection is likely underrepresented by construction. The 30 s minimum applies
  to the reading and inspection codes — `UT`, `RAM`, `UPC`, `CRC`, `RCM`, `RF` — and it is
  precisely there that the loss falls; the transfer and submission codes are exempt
  (Section 4) and are not affected.
- **The exemption makes some counts non-comparable.** Because `CPC`, `PCM`, and `PPC` are
  retained regardless of duration while `RCM` is not, brief console inspections are absorbed
  where brief submissions are not. `RCM` counts are therefore deflated relative to `PCM` counts,
  and the two should not be read against each other as though both were measured on the same
  terms. This bears on the reading of the `RCM → PCM` step in the dominant troubleshooting
  cycle.
- **The scheme codes form, not intention.** `RF` is a reading episode; whether it constituted
  monitoring, reflection, information seeking, uncertainty reduction, or answer retrieval is not
  determinable from the recording. See `tables/04_srl_phase_mapping.csv`, column
  `alternative_readings_not_adopted`.

## 9. Adapting the scheme to other environments

The **categories** are general; the **indicators** are specific to PyCharm and the ChatGPT web
interface. To port the scheme:

1. Keep `tables/01_activity_categories.csv` unchanged.
2. Rewrite the `observable_indicator` and `segment_boundary_rule` columns of
   `tables/02_operational_indicators.csv` for the target IDE and AI tool.
3. Preserve the state-dependence in Section 5.2 — this is the part most often lost in
   reimplementation.
4. Re-establish reliability on the new environment before coding at scale. Reliability does not
   transfer with the instrument.
