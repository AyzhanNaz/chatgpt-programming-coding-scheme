# Behavioural Coding Manual

The complete behavioural coding instrument used in a process-oriented study of undergraduate
students' interaction with ChatGPT during a Python programming assignment.

Screen recordings of undergraduate programming sessions, with ChatGPT available as a permitted
tool, coded into 14 mutually exclusive learning activity categories at the level of the sustained
activity episode, with a separate finer-grained scheme for the textual submissions made to
ChatGPT.

---

## Scope

This repository contains the **instrument**: the categories, the operational indicators, the
thresholds, the decision rules, and a worked example of the output.

It does **not** contain the coded data or the analysis scripts. The screen recordings cannot be
released — participants consented to recording for research analysis, not to publication, and the
recordings contain identifiable material (visible names, file paths, account details). The coded
sequences derived from them are held by the corresponding author; requests for supervised access
for verification purposes will be considered subject to institutional ethics approval.

What this supports, therefore, is **reuse and inspection of the coding procedure** — applying the
scheme to new recordings in another course, another IDE, or with another AI tool, and checking
what the published categories were actually operationalised as. It does not support re-running
the published analyses; that requires the coded sequences.

## Contents

```
├── Behavioural_Coding_Manual.pdf     rendering of CODING_MANUAL.md, for reading
├── CODING_MANUAL.md                  the manual — procedure, thresholds, decision rules
├── tables/
│   ├── 01_activity_categories.csv    the 14 activity codes (article Table 2)
│   ├── 02_operational_indicators.csv observable indicators and boundary rules (Table A1)
│   ├── 03_cognitive_query_scheme.csv query and feedback categories (Table 3)
│   ├── 04_srl_phase_mapping.csv      activity code → SRL phase (Table 4)
│   └── Coding_Tables.xlsx            all four, plus the example, as one workbook
├── examples/
│   ├── sample_coded_sequence.csv     worked example — constructed, not study data
│   ├── sample_cognitive_queries.csv  the query-level rows that join to it
│   └── README.md                     what the example is calibrated to show
├── build/                            regenerate the PDF and the workbook from source
├── CITATION.cff · .zenodo.json · LICENSE.md
```

**The Markdown and the CSVs are the single source.** `Behavioural_Coding_Manual.pdf` and
`Coding_Tables.xlsx` are generated from them by the scripts in `build/`, and are committed only
so that a reader has something to open. Edit the source and rebuild; never edit the PDF or the
workbook directly, or the two will drift apart.

```bash
bash build/build_pdf.sh      # CODING_MANUAL.md    → Behavioural_Coding_Manual.pdf
python build/build_xlsx.py   # tables/*.csv        → tables/Coding_Tables.xlsx
```

## Three things to read before reusing the scheme

**1. The categories are general; the indicators are not.** The category definitions in
`01_activity_categories.csv` transfer unchanged. The `observable_indicator` and
`segment_boundary_rule` columns of `02_operational_indicators.csv` reference PyCharm and the
ChatGPT web interface and must be rewritten for a different environment. §9 of the manual sets
out the porting procedure.

**2. Several codes are defined by what precedes them.** Editing is `CP` when it produces new
functionality and `DP` when it follows a failed execution — identical keystrokes, different codes.
`CPC` rather than `CP` when the inserted text originated in a ChatGPT response. `RCM` while a
console message is read in the IDE, `PCM` once it appears in the ChatGPT input field. A
classifier working from appearance alone will not reproduce this scheme. §5.2 of the manual, and
segments 3, 4, 5, 7 and 8 of the worked example.

**3. The SRL mapping is a theoretical layer, not a measurement.**
`04_srl_phase_mapping.csv` assigns each activity code to the self-regulatory phase it is
positioned to serve. Nothing at that level was observed. The `alternative_readings_not_adopted`
column records the readings the mapping passes over, and the reported inter-rater reliability
establishes only that coders agreed on observable features, not that a cognitive process was
correctly identified. The activity coding can be adopted while the mapping is rejected, which is
why they are separate files.

Related: `03_cognitive_query_scheme.csv` defines seven categories, but **only the four cognitive
inquiry codes were applied** in the study. The three feedback-related codes are published for
reuse, carry no counts, and fall outside the reported κ. Manual §6.1 states the scope; §6.3 gives
the rule separating the two measurement types for anyone applying all seven, and requires
reliability to be re-established first.

## Reliability

κ = .82 for the 14 activity categories; κ = .80 for the four cognitive inquiry categories, on a
randomly selected 20% subset of recordings. Chance agreement is higher over 4 categories than
over 14, so the two coefficients are not equally strong claims. §7 of the manual.

Reliability does not transfer with an instrument. Re-establish it on the target environment
before coding at scale.



## Licence

Creative Commons Attribution 4.0 International (CC BY 4.0). Share and adapt for any purpose,
including commercially, provided appropriate credit is given. See `LICENSE.md`.

## Contact

[Corresponding author name, institutional email, ORCID]
L.N. Gumilyov Eurasian National University, Astana, Kazakhstan
