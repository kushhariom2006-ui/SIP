# Setup Guide for Students

**Smart Grid Analytics using Python** · Skill Internship Programme 2026 · CIoT, MITS Gwalior

This guide assumes you have **never used GitHub** before. Follow it step by step. It takes about 30–45 minutes, most of it waiting for downloads, so do it **as early as possible** — ideally on good Wi-Fi, at home or in the lab.

Course link: **https://github.com/abhisheksharmakv/smart-grid-analytics-sip2026**

---

## What is GitHub? (30-second version)

GitHub is a website where code and files are stored and shared. The course page on GitHub is a **repository** (or "repo"): a folder with all the notebooks, data and documents. You **do not need a GitHub account** to download it.

You will work on **your own copy** on your PC. Nothing you do changes the course page, so you can't break anything.

---

## Choose your path

| | **Path A — your laptop / lab PC** | **Path B — Google Colab (browser only)** |
|---|---|---|
| Install anything? | Yes (Anaconda, once) | No |
| Works offline? | Yes | No, needs internet all the time |
| Day 9 dashboard | ✅ works | ❌ needs a PC — team up with someone on Path A |
| Recommended for | Everyone who has a laptop | Students without a laptop, or as a backup |

**Each team must have at least one member on Path A** (needed for the Day 9 dashboard).

---

## Path A — your laptop or a lab PC

### Step 1 · Download the course from GitHub
1. Open **https://github.com/abhisheksharmakv/smart-grid-analytics-sip2026**
2. Click the green **`<> Code`** button (top right of the file list).
3. Click **Download ZIP**. A file `smart-grid-analytics-sip2026-main.zip` (about 5 MB) is downloaded.
4. **Extract it** — this step is important:
   - **Windows:** open *Downloads*, right-click the ZIP → **Extract All…** → **Extract**.
   - **Mac:** double-click the ZIP.
5. Move the extracted folder **`smart-grid-analytics-sip2026-main`** to a place that is easy to find, e.g. **Documents**.

> ⚠️ Don't open notebooks *inside* the ZIP without extracting. They won't find the data and you'll lose your work.

Inside the folder you should see: `notebooks`, `data`, `dashboard`, `project`, `README.md`, `requirements.txt`, `check_setup.py` …

### Step 2 · Install Anaconda (Python + Jupyter in one installer)
1. Go to **https://www.anaconda.com/download** and download the installer for your system (Windows 64-bit, or Mac Apple-silicon / Intel). You can skip the sign-up/e-mail box.
2. Run the installer and accept the **default options** (install "Just Me").
3. This is a large download (~1 GB) — use good Wi-Fi or the lab.

> Already have Python 3.9 or newer? You can use it instead of Anaconda. On Windows, make sure *"Add python.exe to PATH"* was ticked during installation.

### Step 3 · Open a terminal in the course folder
- **Windows:** press the Start button, type **Anaconda Prompt**, open it.
- **Mac:** open **Terminal** (press Cmd + Space, type *Terminal*).

Now move into the course folder. Type `cd ` (with a space after it), **drag the course folder from File Explorer / Finder into the window**, and press **Enter**. It will look like:

```
cd C:\Users\YourName\Documents\smart-grid-analytics-sip2026-main
```

> Windows: if the folder is on a different drive (e.g. `D:`), first type `D:` and press Enter, then do the `cd` step.

### Step 4 · Install the course libraries (once)
Copy and paste this line and press **Enter**:

```
python -m pip install -r requirements.txt
```

Wait until it finishes (2–10 minutes). Some yellow "WARNING" lines are normal. Red **ERROR** lines are not — see *Troubleshooting* below.

### Step 5 · Check that everything works

```
python check_setup.py
```

Every line should say a version number or **found**, and the last line should be **`All set - see you on Day 1!`**. If you see **MISSING**, see *Troubleshooting*.

### Step 6 · Start Jupyter and open Day 1

```
jupyter notebook
```

Your browser opens with a list of files. Click **`notebooks`** → **`Day01_Python_Data_Stack.ipynb`**. Click the first code cell and press **Shift + Enter** to run it — it should print `Data folder: …`.

> Keep the Anaconda Prompt / Terminal window **open** while you work. Closing it stops Jupyter.

### Every day after that
1. Open **Anaconda Prompt** (Windows) or **Terminal** (Mac).
2. `cd` into the course folder (Step 3).
3. Type `jupyter notebook` and open the day's notebook.
4. **Save often** (Ctrl + S / Cmd + S). Your answers stay in your copy of the notebook.

---

## Path B — Google Colab (no installation)

You need a Google account (your Gmail is fine).

### Open a day's notebook in one click
Click the day's link below. The notebook opens in Colab.

| Day | Open in Colab |
|---|---|
| 1 | [Day 1 — Python data stack](https://colab.research.google.com/github/abhisheksharmakv/smart-grid-analytics-sip2026/blob/main/notebooks/Day01_Python_Data_Stack.ipynb) |
| 2 | [Day 2 — Smart meter EDA](https://colab.research.google.com/github/abhisheksharmakv/smart-grid-analytics-sip2026/blob/main/notebooks/Day02_Smart_Meter_EDA.ipynb) |
| 3 | [Day 3 — Network analytics with pandapower](https://colab.research.google.com/github/abhisheksharmakv/smart-grid-analytics-sip2026/blob/main/notebooks/Day03_Network_Analytics_pandapower.ipynb) |
| 4 | [Day 4 — Scenario and contingency analytics](https://colab.research.google.com/github/abhisheksharmakv/smart-grid-analytics-sip2026/blob/main/notebooks/Day04_Scenario_Contingency_Analytics.ipynb) |
| 5 | [Day 5 — Time-series analysis of load](https://colab.research.google.com/github/abhisheksharmakv/smart-grid-analytics-sip2026/blob/main/notebooks/Day05_Load_Time_Series_Analysis.ipynb) |
| 6 | [Day 6 — ML load forecasting](https://colab.research.google.com/github/abhisheksharmakv/smart-grid-analytics-sip2026/blob/main/notebooks/Day06_ML_Load_Forecasting.ipynb) |
| 7 | [Day 7 — Consumer segmentation and anomalies](https://colab.research.google.com/github/abhisheksharmakv/smart-grid-analytics-sip2026/blob/main/notebooks/Day07_Consumer_Segmentation_Anomaly.ipynb) |
| 8 | [Day 8 — Renewable generation analytics](https://colab.research.google.com/github/abhisheksharmakv/smart-grid-analytics-sip2026/blob/main/notebooks/Day08_Renewable_Generation_Analytics.ipynb) |
| 9 | [Day 9 — Mini-project](https://colab.research.google.com/github/abhisheksharmakv/smart-grid-analytics-sip2026/blob/main/notebooks/Day09_Mini_Project.ipynb) |

### Then, every time
1. **First, save your own copy:** **File → Save a copy in Drive**. A new tab opens with *"Copy of Day01…"* — **work in that tab**. It is saved in your Google Drive (folder *Colab Notebooks*).
   > ⚠️ If you skip this, your work is **lost** when you close the tab.
2. Run the first code cell (**Shift + Enter**). If Colab warns *"This notebook was not authored by Google"*, click **Run anyway**.
3. The first cell downloads the course data from GitHub automatically (a few seconds) and, on Days 3, 4 and 8, installs pandapower/pvlib (about a minute).
4. Next day: open your saved copy from **drive.google.com → Colab Notebooks**, or click the new day's link and save a copy again.

> Colab disconnects after some idle time. If variables are "not defined", use **Runtime → Run before** (or run all cells from the top again).

---

## Optional — a GitHub account to keep your work online

Not required for the course, but useful for your future (internships ask for GitHub profiles):

1. Sign up at **https://github.com/signup** (free).
2. Open the course page and click **Fork** (top right) → **Create fork**. You now have your own copy at `github.com/<your-username>/smart-grid-analytics-sip2026`.
3. The easiest way to upload your work is **GitHub Desktop** (https://desktop.github.com): *File → Clone repository* → choose your fork → work in that folder → **Commit** → **Push origin**.
4. Your mini-project team can share one fork and add teammates under *Settings → Collaborators*.

Please **don't** click *"Pull request"* or *"Contribute"* on the course page — keep your answers in your own copy.

---

## Troubleshooting

| Problem | What to do |
|---|---|
| `'python' is not recognized…` or the Microsoft Store opens | Use **Anaconda Prompt**, not the normal Command Prompt. If you installed Python from python.org, reinstall it and tick *"Add python.exe to PATH"*. |
| `'pip' is not recognized` | Use `python -m pip install -r requirements.txt` (exactly as in Step 4). |
| `No such file or directory: 'requirements.txt'` | You are not inside the course folder. Repeat Step 3 (`cd` + drag the folder). |
| `jupyter` is not recognized | Use `python -m notebook` instead. |
| Notebook says *"Data folder not found"* | You opened the notebook from inside the ZIP or moved it out of the `notebooks` folder. Extract the ZIP (Step 1) and open notebooks from the extracted folder. |
| `ModuleNotFoundError: No module named 'pandapower'` (or pvlib, plotly, …) | The libraries were installed for a different Python. Close Jupyter, run Step 4 again **in the same window** you start Jupyter from, then restart Jupyter. |
| Red ERROR while installing pandapower or pvlib | Check your internet, then run Step 4 again. Still failing? Use Path B (Colab) for Days 3, 4 and 8 and tell a student mentor. |
| Download is very slow | Use the lab PCs or campus Wi-Fi; Anaconda is ~1 GB. |
| Jupyter opens but shows the wrong folder | Close it, `cd` into the course folder first (Step 3), then `jupyter notebook`. |
| Colab: *"Run anyway?"* warning | Click **Run anyway** — the notebook comes from the course page. |
| Colab: my work disappeared | Always use **File → Save a copy in Drive** first and work in the copy. |
| Anything else | Ask your student mentor — and note the exact error message (a photo of the screen helps). |

---

## Setup checklist
- [ ] I downloaded and **extracted** the course folder (Path A), **or** I can open the Day 1 link in Colab (Path B).
- [ ] `python check_setup.py` ends with **All set** (Path A).
- [ ] I opened `Day01_Python_Data_Stack.ipynb` and the first cell printed the data folder.
- [ ] I know which teammate will run the Day 9 dashboard on a laptop.

All ticked? You are ready for the course.
