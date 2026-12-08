# Mini-Project Report — Smart Grid Analytics using Python

**Skill Internship Programme 2026 · Centre for Internet of Things (CIoT), MITS Gwalior**
**Faculty mentor:** Dr. Abhishek Sharma

| | |
|---|---|
| **Team name** | |
| **Members (name, roll no., role)** | 1. … (Data lead) <br> 2. … (Modelling lead) <br> 3. … (Dashboard lead) <br> 4. … (Story lead) |
| **Project option** | P1 / P2 / P3 / P4 / P5 / P6 / P7 / P8 / own |
| **Date of submission** | 17 December 2026 |

> Length: 4–6 pages including figures. Write for a utility engineer who has 10 minutes. Every claim needs a number; every number needs a source (your notebook).

---

## 1. Problem and question (½ page)
- What decision does a utility / grid operator / consumer need to make?
- State **one** question your project answers, in one sentence.
- Why does the answer matter (money, reliability, safety, losses)?

## 2. Data (½–1 page)
- Datasets used (file names, period, resolution, number of consumers/buses). For any real dataset, give the source and licence.
- **Data-quality findings with counts:** missing values, duplicates, invalid readings, missing timestamps.
- Cleaning steps and *why* you chose them (e.g. the gap-filling test from Day 2).

| Check | Count before | Action | Count after |
|---|---|---|---|
| Missing values | | | |
| Invalid values | | | |
| … | | | |

## 3. Method (1 page)
- A **pipeline diagram**: data → cleaning → features / simulation → model → evaluation → dashboard.
- The method(s) you used and the **baseline** you compared against.
- How you validated (train/test split by time, time-series cross-validation, scenario coverage …).
- Key parameters (e.g. number of clusters and how you chose it; PV sizes; load-growth steps).

## 4. Results (1–2 pages)
- One **table** comparing your method with the baseline (e.g. MAE / RMSE / MAPE; precision of top-10 flags; hosting capacity in kW).
- Two or three **figures**, each with a caption that states what the reader should see.
- **Error / sensitivity analysis:** when does your method fail, and why?

## 5. Dashboard (½ page)
- A screenshot, and what a user can do with it (controls → what changes).
- How to run it: `streamlit run dashboard/team_<name>.py`

## 6. Recommendation and limitations (½ page)
- **Recommendation** in 2–3 sentences with numbers.
- **Limitations:** synthetic data, assumptions (e.g. a perfect weather forecast), what you would do with more time or real data.

## 7. Individual contributions
| Member | What they did |
|---|---|
| | |

## References
List the datasets, libraries (e.g. pandas, scikit-learn, pandapower, pvlib, Streamlit) and any papers or web pages you used.

## Appendix — reproducibility
- Python version and the `requirements.txt` used.
- Order in which to run notebooks / scripts.
- Confirmation: *"Restart & Run All completes without errors"* — ☐ Yes
