"""
Smart Grid Analytics Dashboard — starter template (Day 9)
=========================================================
Run from the course folder:
    streamlit run dashboard/app.py

This is a WORKING TEMPLATE. Your team should adapt it to your own mini-project:
change the data, replace the model, add the insights that answer YOUR question.
Every section is marked with "TODO (team)" where you are expected to customise.
"""
from pathlib import Path

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st
from sklearn.ensemble import HistGradientBoostingRegressor

DATA = Path(__file__).resolve().parent.parent / "data"

st.set_page_config(page_title="Smart Grid Analytics Dashboard", layout="wide")


# ──────────────────────────────────────────────────────────────────────────────
# Data loading (cached: runs once, then reused on every interaction)
# ──────────────────────────────────────────────────────────────────────────────
@st.cache_data
def load_demand():
    df = pd.read_csv(DATA / "regional_demand_hourly.csv", parse_dates=["timestamp"], index_col="timestamp")
    df["demand_mw"] = df["demand_mw"].interpolate(method="time")
    season = {12: "Winter", 1: "Winter", 2: "Winter", 3: "Summer", 4: "Summer", 5: "Summer",
              6: "Monsoon", 7: "Monsoon", 8: "Monsoon", 9: "Monsoon", 10: "Post-monsoon", 11: "Post-monsoon"}
    df["season"] = df.index.month.map(season)
    return df


@st.cache_data
def load_smart_meters():
    raw = pd.read_csv(DATA / "smart_meter_30min.csv.gz", parse_dates=["timestamp"])
    master = pd.read_csv(DATA / "consumer_master.csv")
    d = raw.drop_duplicates(subset=["meter_id", "timestamp"]).merge(
        master[["meter_id", "sanctioned_load_kw"]], on="meter_id")
    d.loc[(d["kwh"] < 0) | (d["kwh"] > d["sanctioned_load_kw"]), "kwh"] = np.nan   # Day 2 VEE rule
    idx = pd.date_range(d["timestamp"].min().normalize(),
                        d["timestamp"].max().normalize() + pd.Timedelta("23:30:00"), freq="30min")
    w = d.pivot(index="timestamp", columns="meter_id", values="kwh").reindex(idx)
    w = w.fillna(w.shift(48 * 7)).interpolate(method="time", limit_direction="both")
    return w, master


@st.cache_data
def load_solar():
    return pd.read_csv(DATA / "solar_weather_hourly.csv", parse_dates=["timestamp"], index_col="timestamp")


# ──────────────────────────────────────────────────────────────────────────────
# Forecast model (cached resource: trained once)
# ──────────────────────────────────────────────────────────────────────────────
def make_features(df):
    """Day-ahead features: only information available 24 h before (see Day 5)."""
    X = pd.DataFrame(index=df.index)
    y = df["demand_mw"]
    for lag in (24, 48, 168):
        X[f"lag_{lag}"] = y.shift(lag)
    X["roll24_lag24"] = y.shift(24).rolling(24).mean()
    X["hour"] = df.index.hour
    X["dow"] = df.index.dayofweek
    X["month"] = df.index.month
    X["is_holiday"] = df["is_holiday"]
    X["temperature_c"] = df["temperature_c"]
    X["humidity_pct"] = df["humidity_pct"]
    return X


@st.cache_resource
def train_forecaster():
    df = load_demand()
    X, y = make_features(df), df["demand_mw"]
    ok = X.notna().all(axis=1)
    train = ok & (df.index < "2025-01-01")
    test = ok & (df.index >= "2025-01-01")
    model = HistGradientBoostingRegressor(max_iter=300, learning_rate=0.08, random_state=0)
    model.fit(X[train], y[train])
    return pd.Series(model.predict(X[test]), index=X.index[test], name="forecast_mw")


# ──────────────────────────────────────────────────────────────────────────────
# Sidebar
# ──────────────────────────────────────────────────────────────────────────────
st.sidebar.title("⚡ Smart Grid Analytics")
st.sidebar.caption("SIP 2026 · CIoT, MITS Gwalior")
# TODO (team): put your team name, members and project question here
st.sidebar.markdown("**Team:** _your team name_  \n**Question:** _what decision does this dashboard support?_")
st.sidebar.info("Data are synthetic course datasets (see README).")

demand = load_demand()

tab1, tab2, tab3, tab4 = st.tabs(["📈 Demand overview", "🔮 Forecast", "🏠 Consumers", "☀️ Solar & net load"])

# ──────────────────────────────────────────────────────────────────────────────
# Tab 1 — Demand overview
# ──────────────────────────────────────────────────────────────────────────────
with tab1:
    st.header("Regional demand overview")
    first_day, last_day = demand.index.min().date(), demand.index.max().date()
    c1, c2 = st.columns(2)
    start = c1.date_input("From", first_day, min_value=first_day, max_value=last_day)
    end = c2.date_input("To", last_day, min_value=first_day, max_value=last_day)
    sel = demand.loc[str(start):str(end)]
    if sel.empty:
        st.warning("Empty period — pick 'From' before 'To'.")
    else:
        peak, mean = sel["demand_mw"].max(), sel["demand_mw"].mean()
        k1, k2, k3, k4 = st.columns(4)
        k1.metric("Peak demand", f"{peak:,.0f} MW", help=f"at {sel['demand_mw'].idxmax():%d %b %Y %H:%M}")
        k2.metric("Energy", f"{sel['demand_mw'].sum() / 1000:,.1f} MU")
        k3.metric("Load factor", f"{mean / peak:.2f}")
        k4.metric("Mean temperature", f"{sel['temperature_c'].mean():.1f} °C")

        short = len(sel) <= 24 * 60
        series = sel["demand_mw"] if short else sel["demand_mw"].resample("D").max()
        st.plotly_chart(px.line(series, title="Hourly demand" if short else "Daily peak demand",
                                labels={"value": "MW", "timestamp": ""}))

        left, right = st.columns(2)
        prof = sel.groupby([sel.index.hour, "season"])["demand_mw"].mean().unstack()
        left.plotly_chart(px.line(prof, markers=True, title="Average daily profile by season",
                                  labels={"timestamp": "hour", "value": "MW"}))
        heat = sel.pivot_table(index=sel.index.month, columns=sel.index.hour, values="demand_mw", aggfunc="mean")
        right.plotly_chart(px.imshow(heat, aspect="auto", color_continuous_scale="YlOrRd",
                                     title="Mean demand: month × hour",
                                     labels=dict(x="Hour", y="Month", color="MW")))

# ──────────────────────────────────────────────────────────────────────────────
# Tab 2 — Forecast
# ──────────────────────────────────────────────────────────────────────────────
with tab2:
    st.header("Day-ahead load forecast (gradient boosting)")
    st.caption("Trained on 2023–2024, tested on 2025. Uses actual temperature as a 'perfect weather forecast'.")
    pred = train_forecaster()
    actual = demand.loc[pred.index, "demand_mw"]
    err = pred - actual
    k1, k2, k3 = st.columns(3)
    k1.metric("MAE 2025", f"{err.abs().mean():.1f} MW")
    k2.metric("RMSE 2025", f"{np.sqrt((err ** 2).mean()):.1f} MW")
    k3.metric("MAPE 2025", f"{(err.abs() / actual).mean() * 100:.2f} %")

    day = st.date_input("Show the week starting", pd.Timestamp("2025-05-12").date(),
                        min_value=pred.index.min().date(),
                        max_value=(pred.index.max() - pd.Timedelta(days=7)).date())
    wk = slice(str(day), str((pd.Timestamp(day) + pd.Timedelta(days=6)).date()))
    fig = go.Figure()
    fig.add_scatter(x=actual.loc[wk].index, y=actual.loc[wk], name="Actual", line=dict(color="black"))
    fig.add_scatter(x=pred.loc[wk].index, y=pred.loc[wk], name="Forecast", line=dict(color="red", dash="dash"))
    fig.update_layout(title="Actual vs forecast", yaxis_title="MW")
    st.plotly_chart(fig)
    mape_hour = (err.abs() / actual).groupby(actual.index.hour).mean() * 100
    st.plotly_chart(px.bar(mape_hour, title="MAPE by hour of day (2025)",
                           labels={"value": "MAPE (%)", "timestamp": "hour"}))
    # TODO (team): add your own model comparison, error by day type, or a forecast download button

# ──────────────────────────────────────────────────────────────────────────────
# Tab 3 — Consumers
# ──────────────────────────────────────────────────────────────────────────────
with tab3:
    st.header("Consumer analytics (smart meters, Jan–Jun 2025)")
    wide, master = load_smart_meters()
    kw = wide * 2                                               # kWh per 30 min -> average kW
    c1, c2 = st.columns(2)
    all_cats, all_feeders = sorted(master["category"].unique()), sorted(master["feeder_id"].unique())
    cats = c1.multiselect("Category", all_cats, default=all_cats)
    feeders = c2.multiselect("Feeder", all_feeders, default=all_feeders)
    ids = master.query("category in @cats and feeder_id in @feeders")["meter_id"].tolist()
    if not ids:
        st.warning("No consumers match the filters.")
    else:
        group = kw[ids].sum(axis=1)
        k1, k2, k3, k4 = st.columns(4)
        k1.metric("Consumers", len(ids))
        k2.metric("Group peak", f"{group.max():,.0f} kW")
        k3.metric("Load factor", f"{group.mean() / group.max():.2f}")
        k4.metric("Diversity factor", f"{kw[ids].max().sum() / group.max():.2f}")

        cat_of = master.set_index("meter_id")["category"]
        prof = kw[ids].groupby(kw.index.time).mean().T.groupby(cat_of).mean().T
        prof.index = [t.strftime("%H:%M") for t in prof.index]
        st.plotly_chart(px.line(prof, title="Average consumer profile by category (kW)",
                                labels={"index": "time", "value": "kW"}))

        # Simple anomaly screen: compare the last 6 weeks with the first 6 weeks of each meter
        X = kw[ids]
        n6 = 48 * 42                                            # 6 weeks of 30-min intervals
        night = (X.index.hour >= 22) | (X.index.hour < 6)
        first, last = X.iloc[:n6], X.iloc[-n6:]
        night_first = first[night[:n6]].sum() / first.sum()
        night_last = last[night[-n6:]].sum() / last.sum()
        screen = pd.DataFrame({"last/first ratio": (last.mean() / first.mean()).round(2),
                               "night share first": night_first.round(2),
                               "night share last": night_last.round(2)})
        screen = screen.join(master.set_index("meter_id")[["category", "feeder_id"]])
        st.subheader("Anomaly screen (simple rules — refine with your Day 7 model)")
        st.caption("Most consumers use MORE in summer (ratio > 1). A ratio well below 1, or a big fall in the "
                   "night share, deserves a closer look — it is not proof of theft.")
        st.dataframe(screen.sort_values("last/first ratio").head(10))

        m = st.selectbox("Inspect a meter", ids, index=ids.index(screen["last/first ratio"].idxmin()))
        daily = kw[m].resample("D").mean() * 24
        st.plotly_chart(px.line(daily, title=f"{m}: daily energy (kWh/day)",
                                labels={"value": "kWh/day", "index": ""}))

# ──────────────────────────────────────────────────────────────────────────────
# Tab 4 — Solar & net load
# ──────────────────────────────────────────────────────────────────────────────
with tab4:
    st.header("What does solar do to the net load?")
    solar = load_solar()
    cap = st.slider("Installed solar PV capacity (MW AC)", 0, 400, 150, step=25)
    season = st.radio("Season", ["Winter", "Summer", "Monsoon", "Post-monsoon"], horizontal=True)
    # Simple PV estimate from horizontal irradiance (Day 8 shows the full pvlib model)
    pv = (cap * solar["ghi_wm2"] / 1000 * 0.80).clip(upper=cap).rename("pv_mw")
    d25 = demand.loc["2025"].join(pv)
    d25["net_load_mw"] = d25["demand_mw"] - d25["pv_mw"]
    s = d25[d25["season"] == season]
    prof = s.groupby(s.index.hour)[["demand_mw", "pv_mw", "net_load_mw"]].mean()
    st.plotly_chart(px.line(prof, markers=True, title=f"Average {season.lower()} day — the 'duck curve'",
                            labels={"timestamp": "hour", "value": "MW"}))
    k1, k2, k3 = st.columns(3)
    k1.metric("PV energy share 2025", f"{d25['pv_mw'].sum() / d25['demand_mw'].sum() * 100:.1f} %")
    k2.metric("Minimum net load", f"{d25['net_load_mw'].min():,.0f} MW")
    k3.metric("Max 3-hour net-load ramp", f"{d25['net_load_mw'].diff(3).max():,.0f} MW")
    # TODO (team): add storage, curtailment or tariff scenarios relevant to your question
