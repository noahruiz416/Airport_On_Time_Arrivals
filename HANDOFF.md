# Handoff

The current state of this repository, for the next person or agent. AGENTS.md explains when to read and update it.

**Updated:** 2026-12-27

## State

A finished project from February 2022. The report in the README is kept as written, apart from one marked correction. The README also has run instructions, a table of reproduced results and the known limitations.

## In progress

| Task | Branch | Who | Where it stands |
| --- | --- | --- | --- |
| None | | | |

## Next

- Owner: if the SAS code or the appendix still exists, add it, or remove the references to it from the report.
- Owner: decide whether the regression notebook should be corrected (see the first limitation in the README). It was left unchanged as the original record.

## Good to know

- `python get_data.py` recreates `ON_TIME_2.csv` from the original source. The file is ignored by Git.
- The pinned versions need Python 3.9 or 3.10. With seaborn 0.13.2 the fourth cell of the EDA notebook runs for minutes and draws one bar per flight.
- The Durbin-Watson statistic differs from the saved output (1.867 instead of 1.951) because it depends on the order of the rows. The coefficients do not.

## Log

**2026-12-27, Claude Code, `claude/sharp-maxwell-ig09au`.** Added WRITING_STYLE.md, a line about it in AGENTS.md, and revised the wording of the text added in 2026 to follow it. The facts and the original text are unchanged. Ran `get_data.py` again, and it saved the same 57,256 flights.

**2026-12-27, Claude Code, `claude/sharp-maxwell-ig09au`.** Independent review. Fitted the models again with separate code and all numbers in the table matched. The correction for Security Delay now says that it comes from a new fit, and the status section explains why the reported p value does not fit the reported R². Tried other samples (all of New York, JFK arrivals, blank causes as 0): none gives both an R² of 0.0013 and a p value below 0.0001. Ran the README steps and both notebooks on Python 3.10, and the regression notebook on 3.9. Not run: the original SAS code, which is not in the repository.

**2026-12-27, Claude Code, `claude/sharp-maxwell-ig09au`.** Added `get_data.py`, `requirements.txt`, run instructions, a status section and one marked correction (the p value for Security Delay). Ran the README steps from a clean copy on Python 3.10, and both notebooks on 3.9 and 3.10. Fitted the five models of the report again in Python. Not run: the original SAS code, which is not in the repository.
