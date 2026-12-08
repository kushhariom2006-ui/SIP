# Day 10 · Evaluation and Exhibition

**Friday, 18 December 2026** · Smart Grid Analytics using Python · Skill Internship Programme 2026
Centre for Internet of Things (CIoT), MITS Gwalior · Faculty mentor: Dr. Abhishek Sharma

---

## 1. Schedule of the day

| Step | Activity |
|---|---|
| 1 | Teams set up laptops at their stalls; dashboards running; report PDF open |
| 2 | **Project presentations** — 7 min talk + live demo, 3 min questions, per team |
| 3 | Lunch |
| 4 | **Exhibition** — open stalls; visitors (faculty, students, guests) walk around; evaluators conduct **individual vivas** at the stalls |
| 5 | **Peer feedback** (form below) and course feedback |
| 6 | Results, best-project awards, closing remarks |


## 2. What each team brings
- Laptop with the **dashboard running** (`streamlit run dashboard/team_<name>.py`) and a charger.
- Pipeline notebook (runs with *Restart & Run All*).
- Report (PDF) and slides (7 slides).
- Optional: an A3 poster or printed one-page summary for the stall.

---

## 3. Evaluation rubric (100 marks)

### A. Continuous assessment during Days 1–8 (30 marks) — individual

| Component | Marks | Evidence |
|---|---|---|
| Attendance and participation | 10 | Attendance register; engagement in hands-on sessions |
| Daily exercises completed | 10 | Exercises attempted in the daily notebooks (checked at random on 2–3 days) |
| Daily log | 5 | The 5-line log at the end of each day's notebook |
| Daily quiz ("Check your understanding") | 5 | Short oral/written checks at the end of the day |

### B. Mini-project (50 marks) — team, scaled individually by the viva where needed

| Criterion | Excellent (full marks) | Satisfactory (about half) | Weak (little or none) | Marks |
|---|---|---|---|---|
| **1. Problem and question** | Clear, specific question linked to a real utility decision | Question stated but vague | No clear question | 5 |
| **2. Data handling** | Quality issues found and counted; cleaning justified (e.g. tested gap filling); validation assertions | Cleaning done but not justified or counted | Data used as-is, errors left in | 10 |
| **3. Method and validation** | Correct method, compared with a baseline, validated properly (chronological split / TS-CV / scenarios) | Method applied but no baseline or weak validation | Method misapplied, or leakage | 10 |
| **4. Results and insight** | Results quantified; error/sensitivity analysis; clear recommendation with limitations | Results shown with little interpretation | Plots without conclusions | 10 |
| **5. Dashboard** | Runs; interactive controls change the answer; clean layout | Runs; mostly static | Does not run | 8 |
| **6. Code quality and reproducibility** | Restart & Run All works; functions, comments, seeds, relative paths | Runs with manual fixes | Does not run | 4 |
| **7. Report** | Follows the template; concise; figures captioned; contributions stated | Incomplete sections | Missing | 3 |

### C. Presentation and viva (20 marks) — individual

| Component | Marks | What the evaluator looks for |
|---|---|---|
| Presentation and demo | 8 | Clear story in 7 minutes; demo works; time kept (team mark) |
| Individual viva | 12 | Each member explains the data cleaning, the method and the main result, and answers 2–3 questions from the bank below |

**Grade bands (suggested):** ≥ 85 Outstanding · 70–84 Excellent · 55–69 Good · 40–54 Satisfactory · < 40 Needs improvement.

---

## 4. Viva question bank (pick 2–3 per student)

**Data and cleaning (Days 1–2)**
1. Your smart meter recorded 0.9 kWh in a 30-minute interval. What was the average demand in kW?
2. How did you find missing timestamps, and why does `isna()` alone not find them?
3. Why did you set values above a limit to NaN instead of deleting the rows?
4. Which gap-filling method did you use, and how do you know it is better than the alternative?
5. Define load factor and diversity factor. What would a diversity factor of 1 mean?
6. What does a steep load duration curve tell a planner?

**Network simulation (Days 3–4)**
7. What does a power flow calculate? What are slack, PV and PQ buses?
8. Why do voltages fall towards the end of a radial feeder?
9. What is the N-1 criterion? Why does a non-converged power flow need special handling in a batch study?
10. How did you define your severity index? What are its weaknesses?

**Forecasting (Days 5–6)**
11. Why can a day-ahead model not use the demand of 1 hour ago as a feature?
12. What is data leakage? Give an example from load forecasting.
13. Why must time-series data not be shuffled for cross-validation?
14. When is MAPE misleading?
15. Why was your model worse on holidays / particular months?

**Consumers (Day 7)**
16. Why do we normalise load profiles before clustering?
17. How did you choose the number of clusters?
18. Your model flags a consumer as anomalous. Is that proof of theft? What happens next?
19. How could summer weather produce false alarms in theft detection?

**Renewables (Day 8)**
20. Define capacity utilisation factor. Why is a CUF of 19 % normal for solar PV in India?
21. What is the "duck curve" and why is the evening ramp a problem for the grid operator?
22. Why does rooftop PV raise voltages on an LV feeder at midday?

**Project-specific**
23. What would change if you had real data instead of the course data?
24. What is the single most important limitation of your result?
25. If the utility gave you one more week, what would you do next?

---

## 5. Peer feedback form (one per team, about another team's stall)

| | |
|---|---|
| Your team | |
| Team you visited | |

| Question | 1 (poor) – 5 (excellent) |
|---|---|
| The question they answered was clear | |
| Their data cleaning was convincing | |
| The results were compared with a baseline | |
| The dashboard was useful and easy to use | |
| I understood their recommendation | |

**One thing they did very well:** …………………………………………

**One suggestion:** …………………………………………

---

## 6. Evaluator score sheet (per team)

| Team: | Project: | Evaluator: |
|---|---|---|

| Criterion | Max | Score | Comment |
|---|---|---|---|
| B1 Problem and question | 5 | | |
| B2 Data handling | 10 | | |
| B3 Method and validation | 10 | | |
| B4 Results and insight | 10 | | |
| B5 Dashboard | 8 | | |
| B6 Code quality | 4 | | |
| B7 Report | 3 | | |
| C1 Presentation and demo (team) | 8 | | |
| **Team subtotal** | **58** | | |

| Student | A (30) | C2 Viva (12) | Team subtotal (58) | **Total (100)** |
|---|---|---|---|---|
| | | | | |
| | | | | |
| | | | | |
| | | | | |
