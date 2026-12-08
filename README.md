# Smart Grid Analytics using Python

**Skill Internship Programme 2026 · 07–18 December 2026**
Centre for Internet of Things (CIoT), MITS Gwalior · Faculty mentor: **Dr. Abhishek Sharma**
For B.Tech. II year students · Prerequisites: basic Python; basic electrical quantities (voltage, current, power and energy)

> 🚀 **New to GitHub or Python? Start with the step-by-step [Setup Guide](SETUP_GUIDE.md).** It shows how to download the course, install Python, or work entirely in Google Colab.

---

## What you will learn
By the end of the ten days you will be able to:
- clean, explore and visualise power-system and smart-meter time-series data;
- run batch network simulations and turn the results into ranked insights on voltages, loading and losses;
- build, validate and compare short-term load-forecasting models;
- segment consumers and detect abnormal consumption patterns;
- quantify the effect of solar PV on net load and on network voltages;
- deliver an end-to-end analytics project with a dashboard and reproducible code.

## Day-wise plan

| Day | Date | Topic | Notebook | Hands-on outcome |
|---|---|---|---|---|
| 1 | Mon 07 Dec | Python data stack for power-system analytics; types and sources of grid data | `notebooks/Day01_Python_Data_Stack.ipynb` · [▶ Colab](https://colab.research.google.com/github/abhisheksharmakv/smart-grid-analytics-sip2026/blob/main/notebooks/Day01_Python_Data_Stack.ipynb) | Load and explore a grid demand dataset; daily, weekly and seasonal load curves |
| 2 | Tue 08 Dec | Exploratory data analysis of smart-meter data | `notebooks/Day02_Smart_Meter_EDA.ipynb` · [▶ Colab](https://colab.research.google.com/github/abhisheksharmakv/smart-grid-analytics-sip2026/blob/main/notebooks/Day02_Smart_Meter_EDA.ipynb) | Cleaning pipeline; load duration curve, peak demand, load factor, diversity factor; heat maps |
| 3 | Wed 09 Dec | Network analytics with pandapower (IEEE 14- and 30-bus) | `notebooks/Day03_Network_Analytics_pandapower.ipynb` · [▶ Colab](https://colab.research.google.com/github/abhisheksharmakv/smart-grid-analytics-sip2026/blob/main/notebooks/Day03_Network_Analytics_pandapower.ipynb) | Voltage profile, line loading and losses analysed in pandas; weak buses and heavily loaded lines ranked |
| 4 | Thu 10 Dec | Scenario and contingency analytics | `notebooks/Day04_Scenario_Contingency_Analytics.ipynb` · [▶ Colab](https://colab.research.google.com/github/abhisheksharmakv/smart-grid-analytics-sip2026/blob/main/notebooks/Day04_Scenario_Contingency_Analytics.ipynb) | Hundreds of load-growth and N-1 runs collected into DataFrames; violation statistics and severity ranking |
| 5 | Fri 11 Dec | Time-series analysis of load | `notebooks/Day05_Load_Time_Series_Analysis.ipynb` · [▶ Colab](https://colab.research.google.com/github/abhisheksharmakv/smart-grid-analytics-sip2026/blob/main/notebooks/Day05_Load_Time_Series_Analysis.ipynb) | Decomposition, autocorrelation, feature engineering; naive and linear-regression baselines; MAE, RMSE, MAPE |
| 6 | Mon 14 Dec | Machine learning for load forecasting | `notebooks/Day06_ML_Load_Forecasting.ipynb` · [▶ Colab](https://colab.research.google.com/github/abhisheksharmakv/smart-grid-analytics-sip2026/blob/main/notebooks/Day06_ML_Load_Forecasting.ipynb) | Random forest and gradient boosting; time-series CV and tuning; error analysis by hour and day type |
| 7 | Tue 15 Dec | Consumer analytics: segmentation and anomaly detection | `notebooks/Day07_Consumer_Segmentation_Anomaly.ipynb` · [▶ Colab](https://colab.research.google.com/github/abhisheksharmakv/smart-grid-analytics-sip2026/blob/main/notebooks/Day07_Consumer_Segmentation_Anomaly.ipynb) | k-means segmentation of daily profiles; anomaly flagging with isolation forest |
| 8 | Wed 16 Dec | Renewable generation analytics | `notebooks/Day08_Renewable_Generation_Analytics.ipynb` · [▶ Colab](https://colab.research.google.com/github/abhisheksharmakv/smart-grid-analytics-sip2026/blob/main/notebooks/Day08_Renewable_Generation_Analytics.ipynb) | PV generation with pvlib; CUF, variability, ramps; duck curve; time-series power flow with rooftop PV |
| 9 | Thu 17 Dec | Mini-project in teams | `notebooks/Day09_Mini_Project.ipynb` · [▶ Colab](https://colab.research.google.com/github/abhisheksharmakv/smart-grid-analytics-sip2026/blob/main/notebooks/Day09_Mini_Project.ipynb) + `dashboard/app.py` | End-to-end pipeline, Streamlit dashboard, report and slides |
| 10 | Fri 18 Dec | Evaluation and exhibition | `project/Day10_Evaluation_and_Exhibition.md` | Presentations, exhibition, viva |

**Every day's notebook has the same structure:** learning outcomes and plan → lecture notes in the text cells → guided hands-on code → ✏️ exercises with hidden solutions → "Check your understanding" quiz → a 5-line daily log.

## What is in this folder

```
smart-grid-analytics-sip2026/
├── README.md                  ← this overview
├── SETUP_GUIDE.md             ← step-by-step setup for beginners (start here)
├── Student_Handbook_Smart_Grid_Analytics.pdf / .docx  ← printable student handbook
├── requirements.txt           ← Python libraries
├── check_setup.py             ← run once before Day 1
├── notebooks/                 ← Day01 … Day09 (one notebook per day)
├── data/                      ← course datasets + the script that generates them
├── dashboard/app.py           ← Streamlit dashboard template (Day 9)
└── project/                   ← mini-project report template, Day 10 rubric and exhibition plan
```

## Get started
**Course repository:** https://github.com/abhisheksharmakv/smart-grid-analytics-sip2026

📘 **Full step-by-step instructions for beginners: [SETUP_GUIDE.md](SETUP_GUIDE.md)**

**Quick version — laptop or lab PC (recommended; needed for the Day 9 dashboard):**
1. Click the green **Code** button → **Download ZIP**, and **extract** it.
2. Install [Anaconda](https://www.anaconda.com/download) (Python + Jupyter).
3. Open *Anaconda Prompt* (Windows) or *Terminal* (Mac), `cd` into the extracted folder and run:
   ```bash
   python -m pip install -r requirements.txt
   python check_setup.py
   jupyter notebook
   ```
4. Open `notebooks/Day01_Python_Data_Stack.ipynb`.

**Quick version — Google Colab (no installation):** click a **▶ Colab** link in the day-wise plan above, then immediately use **File → Save a copy in Drive** and work in the copy. The first cell downloads the course data automatically.

Every student works on **their own copy**. Already know Git? `git clone https://github.com/abhisheksharmakv/smart-grid-analytics-sip2026.git`, or **Fork** the repository to keep your work on GitHub. Please don't open pull requests with your exercise answers.

## Datasets

| File | Content | Used on |
|---|---|---|
| `regional_demand_hourly.csv` | Hourly demand (MW) of a regional distribution utility in Central India, 2023–2025, with temperature, humidity and a holiday flag | Days 1, 5, 6, 8, 9 |
| `smart_meter_30min.csv.gz` | 30-minute energy (kWh) of 100 consumers, Jan–Jun 2025, long format, **with realistic data-quality problems** | Days 2, 7, 9 |
| `consumer_master.csv` | Category (residential / commercial / small industry), sanctioned load and feeder of each meter | Days 2, 7, 9 |
| `solar_weather_hourly.csv` | Hourly irradiance (GHI, DNI, DHI), temperature and wind at Gwalior, 2025 | Days 8, 9 |
| IEEE 14-bus, IEEE 30-bus, CIGRE LV network | Standard test networks built into pandapower | Days 3, 4, 8 |

> **About the data.** The datasets are **synthetic**. They are generated by `data/generate_datasets.py` to behave like a Madhya Pradesh distribution utility: a winter peak from agricultural pumping, a summer cooling load, festival dips, and smart-meter faults and theft patterns. Synthetic data means that everyone gets identical results, nothing is confidential, and the course runs offline. To regenerate the files, run `python data/generate_datasets.py`.

### Real open datasets for projects and further practice
- **UCI — Individual household electric power consumption** (1-minute data from one household, about 4 years).
- **Smart meters in London / Low Carbon London** (about 5 500 households, half-hourly, 2011–2014).
- **Open Power System Data — time series** (hourly load, wind and solar, European countries).
- **Grid-India (formerly POSOCO) and SLDC reports** (Indian state and regional demand).
- **PVGIS (EU JRC)** — solar radiation for any Indian location: `pvlib.iotools.get_pvgis_tmy(lat, lon)`.

Always check the licence of a dataset and cite it in your report.

## Assessment (100 marks)
| Component | Marks |
|---|---|
| Continuous assessment, Days 1–8 (attendance, exercises, daily logs, quizzes) | 30 |
| Mini-project (data handling, method, insight, dashboard, code, report) | 50 |
| Presentation, demo and individual viva | 20 |

The full rubric, viva question bank and exhibition plan are in `project/Day10_Evaluation_and_Exhibition.md`. The mini-project options are described in the Day 9 notebook. **Teams of 3–4 are formed on Day 6, and each team picks its project on Day 7**, so that Day 9 can be spent building.

## Software
Python 3 · Jupyter Notebook / Google Colab · NumPy · pandas · Matplotlib · Plotly · statsmodels · scikit-learn · pandapower · pvlib · Streamlit

## Tips for success
- Run the cells **in order**. If something behaves strangely, use *Kernel → Restart & Run All*.
- **Try each exercise before** opening its solution.
- Keep the functions you write (for example the Day 2 cleaning function): you will reuse them in your project.
- Ask "**what decision would this help someone make?**" of every chart you draw.
#   S I P  
 