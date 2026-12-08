"""
Generate the course datasets for "Smart Grid Analytics using Python".

All datasets are SYNTHETIC but statistically realistic for a Central-India
(Gwalior region, Madhya Pradesh) distribution utility. They are generated so the
whole course runs offline and every student gets identical data.

Run once from the course folder:
    python data/generate_datasets.py

Outputs (in the data/ folder):
    regional_demand_hourly.csv     3 years of hourly demand (MW) + weather
    smart_meter_30min.csv.gz       100 consumers, 6 months, 30-minute kWh (long format, with data-quality issues)
    consumer_master.csv            category, sanctioned load and feeder of each meter
    solar_weather_hourly.csv       1 year of hourly irradiance and weather at Gwalior (for pvlib)

Answer keys (instructor only, written to ../instructor/ when run with --answer-keys):
    anomaly_ground_truth.csv, consumer_archetypes_answer_key.csv
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
INSTRUCTOR = HERE.parent / "instructor"
SEED = 2026

LAT, LON, TZ = 26.22, 78.18, "Asia/Kolkata"  # Gwalior

# Monthly normal daily-mean temperature (deg C) and relative humidity (%) for Gwalior
T_MONTHLY = [15.5, 19.0, 25.0, 31.0, 34.5, 33.5, 30.0, 29.0, 28.5, 26.0, 21.0, 16.5]
RH_MONTHLY = [60, 50, 38, 26, 25, 45, 75, 80, 72, 55, 52, 58]
# Diurnal temperature swing (half amplitude, deg C) - large in dry months, small in monsoon
T_SWING = [7.0, 7.5, 8.0, 8.0, 7.5, 6.0, 3.5, 3.0, 4.0, 6.5, 7.5, 7.0]

HOLIDAYS = pd.to_datetime([
    # 2023
    "2023-01-26", "2023-03-08", "2023-04-22", "2023-08-15", "2023-10-02", "2023-10-24", "2023-11-12", "2023-12-25",
    # 2024
    "2024-01-26", "2024-03-25", "2024-04-11", "2024-08-15", "2024-10-02", "2024-10-12", "2024-10-31", "2024-12-25",
    # 2025
    "2025-01-26", "2025-03-14", "2025-03-31", "2025-08-15", "2025-10-02", "2025-10-20", "2025-12-25",
])


def _smooth_monthly(values, ts):
    """Interpolate monthly normals smoothly to any timestamps (values at mid-month)."""
    doy = ts.dayofyear.values + ts.hour.values / 24.0
    mid = np.array([15.5 + 30.42 * m for m in range(12)])
    x = np.concatenate([mid - 365, mid, mid + 365])
    y = np.tile(values, 3)
    return np.interp(doy, x, y)


def _ar1(n, phi, sd, rng):
    e = rng.normal(0, sd * np.sqrt(1 - phi ** 2), n)
    out = np.empty(n)
    out[0] = rng.normal(0, sd)
    for i in range(1, n):
        out[i] = phi * out[i - 1] + e[i]
    return out


def weather(ts, rng):
    """Hourly temperature and humidity for the given timestamps."""
    n = len(ts)
    t_mean = _smooth_monthly(T_MONTHLY, ts)
    swing = _smooth_monthly(T_SWING, ts)
    hour = ts.hour.values
    diurnal = np.cos(2 * np.pi * (hour - 15) / 24)  # warmest ~15:00
    # day-level anomaly (heat waves / cold waves), persistent over days
    days = (ts.normalize() - ts.normalize()[0]).days.values
    day_anom = _ar1(days.max() + 1, 0.85, 2.2, rng)[days]
    temp = t_mean + swing * diurnal + day_anom + rng.normal(0, 0.6, n)
    rh = _smooth_monthly(RH_MONTHLY, ts) - 0.9 * swing * diurnal - 1.5 * day_anom + rng.normal(0, 4, n)
    return np.round(temp, 1), np.clip(np.round(rh), 8, 100)


# --------------------------------------------------------------------------------------
# 1. Regional demand (hourly, MW)
# --------------------------------------------------------------------------------------
def regional_demand(rng):
    ts = pd.date_range("2023-01-01 00:00", "2025-12-31 23:00", freq="h")
    n = len(ts)
    temp, rh = weather(ts, rng)
    hour, dow, month = ts.hour.values, ts.dayofweek.values, ts.month.values
    years = (ts - ts[0]).days.values / 365.25

    # Domestic + commercial hourly shape (morning and evening peaks)
    shape = np.array([0.62, 0.57, 0.54, 0.53, 0.55, 0.63, 0.78, 0.90, 0.95, 0.93, 0.90, 0.88,
                      0.86, 0.84, 0.83, 0.84, 0.88, 0.96, 1.08, 1.15, 1.13, 1.03, 0.88, 0.73])
    base = 360 * (1 + 0.055) ** years * shape[hour]

    # Weekly and holiday effects on the non-agricultural part
    week = np.where(dow == 6, 0.92, np.where(dow == 5, 0.97, 1.0))
    is_hol = ts.normalize().isin(HOLIDAYS)
    base = base * week * np.where(is_hol, 0.88, 1.0)

    # Cooling load: grows with temperature above 26 C, stronger when humid and in the evening
    cdd = np.clip(temp - 26, 0, None)
    cooling = 7.5 * cdd * (1 + 0.004 * (rh - 40)) * (0.75 + 0.45 * (shape[hour] > 1.0)) * (1 + 0.06) ** years
    # Heating / water heating: cold mornings
    hdd = np.clip(14 - temp, 0, None)
    heating = 4.0 * hdd * np.isin(hour, [5, 6, 7, 8, 9])

    # Agricultural pumping (rabi season Nov-Feb, peaks Dec-Jan), mostly night & early-morning supply blocks
    agri_season = _smooth_monthly([1.00, 0.80, 0.35, 0.10, 0.05, 0.05, 0.0, 0.0, 0.10, 0.45, 0.85, 1.00], ts)
    agri_hour = np.array([1.0, 1.0, 1.0, 1.0, 1.0, 0.95, 0.75, 0.55, 0.50, 0.55, 0.60, 0.60,
                          0.60, 0.60, 0.55, 0.45, 0.35, 0.30, 0.30, 0.35, 0.50, 0.75, 0.95, 1.0])
    agri = 240 * agri_season * agri_hour[hour] * (1 + 0.04) ** years

    demand = (base + cooling + heating + agri) * np.exp(_ar1(n, 0.9, 0.025, rng))
    demand = np.round(demand, 1)

    df = pd.DataFrame({
        "timestamp": ts,
        "demand_mw": demand,
        "temperature_c": temp,
        "humidity_pct": rh.astype(int),
        "is_holiday": is_hol.astype(int),
    })
    # SCADA data gaps: a few short blocks of missing demand
    for start in rng.choice(n - 10, 12, replace=False):
        df.loc[start:start + rng.integers(1, 6), "demand_mw"] = np.nan
    return df


# --------------------------------------------------------------------------------------
# 2. Smart meters (30-minute kWh, 100 consumers, Jan-Jun 2025)
# --------------------------------------------------------------------------------------
ARCHETYPES = {
    # name: (category, share, kW scale range, 48-slot shape generator)
    "res_working": "Residential",
    "res_home": "Residential",
    "res_night_ac": "Residential",
    "commercial_shop": "Commercial",
    "office": "Commercial",
    "industry_1shift": "Small Industry",
    "industry_24h": "Small Industry",
}


def _bump(x, centre, width, height):
    return height * np.exp(-0.5 * ((x - centre) / width) ** 2)


def archetype_shape(name, h):
    """Daily shape (kW per kW-scale) on a 48-slot grid, h = hour of day as float."""
    if name == "res_working":
        return 0.18 + _bump(h, 7.5, 1.2, 0.55) + _bump(h, 20.5, 1.8, 0.85)
    if name == "res_home":
        return 0.22 + _bump(h, 8.5, 1.5, 0.35) + _bump(h, 13.0, 2.5, 0.30) + _bump(h, 20.0, 2.0, 0.65)
    if name == "res_night_ac":
        return 0.20 + _bump(h, 8.0, 1.3, 0.30) + _bump(h, 21.0, 1.5, 0.50) + _bump(h, 1.5, 3.0, 0.55) + _bump(h, 25.5, 3.0, 0.55)
    if name == "commercial_shop":
        return 0.08 + 0.75 / (1 + np.exp(-(h - 10.0) * 3)) / (1 + np.exp((h - 21.5) * 3)) + _bump(h, 19.5, 1.5, 0.2)
    if name == "office":
        return 0.10 + 0.85 / (1 + np.exp(-(h - 9.5) * 3)) / (1 + np.exp((h - 18.0) * 3))
    if name == "industry_1shift":
        return 0.12 + 0.88 / (1 + np.exp(-(h - 8.8) * 4)) / (1 + np.exp((h - 17.8) * 4)) - _bump(h, 13.25, 0.4, 0.35)
    if name == "industry_24h":
        return 0.85 + 0.05 * np.sin(2 * np.pi * h / 24)
    raise ValueError(name)


def smart_meters(rng):
    ts = pd.date_range("2025-01-01 00:00", "2025-06-30 23:30", freq="30min")
    n_t = len(ts)
    temp, _ = weather(ts, np.random.default_rng(SEED + 7))
    h = ts.hour.values + ts.minute.values / 60
    dow = ts.dayofweek.values
    is_hol = ts.normalize().isin(HOLIDAYS)

    plan = (["res_working"] * 28 + ["res_home"] * 22 + ["res_night_ac"] * 14 + ["commercial_shop"] * 14
            + ["office"] * 8 + ["industry_1shift"] * 9 + ["industry_24h"] * 5)
    rng.shuffle(plan)
    meters, master = {}, []
    scale_kw = {"res_working": (0.4, 1.1), "res_home": (0.35, 0.9), "res_night_ac": (0.7, 1.6),
                "commercial_shop": (1.5, 4.0), "office": (4.0, 12.0), "industry_1shift": (15.0, 45.0),
                "industry_24h": (10.0, 30.0)}
    for i, arch in enumerate(plan):
        mid = f"MTR{i + 1:03d}"
        lo, hi = scale_kw[arch]
        scale = rng.uniform(lo, hi)
        shift = rng.normal(0, 0.5)  # each household is a bit earlier/later
        shape = archetype_shape(arch, (h - shift) % 24)
        cat = ARCHETYPES[arch]
        # weekly behaviour
        if cat == "Residential":
            wk = np.where(dow >= 5, 1.08, 1.0)
        elif arch == "industry_24h":
            wk = np.ones(n_t)
        else:
            wk = np.where(dow == 6, 0.25 if arch != "commercial_shop" else 0.6, 1.0)
            wk = wk * np.where(is_hol, 0.35, 1.0)
        # temperature sensitivity (fans / coolers / AC)
        sens = {"Residential": 0.045, "Commercial": 0.03, "Small Industry": 0.008}[cat]
        if arch == "res_night_ac":
            sens = 0.08
        cool = 1 + sens * np.clip(temp - 27, 0, None)
        heat = 1 + (0.03 * np.clip(14 - temp, 0, None) if cat == "Residential" else 0)
        noise = np.exp(_ar1(n_t, 0.6, 0.18 if cat == "Residential" else 0.08, rng))
        kw = scale * shape * wk * cool * heat * noise
        meters[mid] = kw * 0.5  # kWh in 30 minutes
        sanctioned = max(1.0, np.ceil(scale * 2.5 * 2) / 2)
        master.append({"meter_id": mid, "category": cat, "sanctioned_load_kw": sanctioned,
                       "feeder_id": f"F{rng.integers(1, 5)}", "_archetype": arch})

    master = pd.DataFrame(master)

    # ---- Inject anomalies (theft / tampering / meter faults) ----
    truth = []
    res_ids = master.loc[master.category != "Small Industry", "meter_id"].tolist()
    chosen = rng.choice(res_ids, 9, replace=False)
    kinds = ["bypass_drop"] * 4 + ["night_tamper"] * 2 + ["stuck_meter"] * 2 + ["spiky_fault"]
    for mid, kind in zip(chosen, kinds):
        x = meters[mid]
        start_day = int(rng.integers(50, 130))
        s = start_day * 48
        if kind == "bypass_drop":       # part of the load is moved to a direct hook / bypass
            x[s:] *= rng.uniform(0.3, 0.5)
        elif kind == "night_tamper":    # meter disabled at night
            night = (h >= 22) | (h < 6)
            x[s:][night[s:]] *= 0.05
        elif kind == "stuck_meter":     # register stuck -> nearly constant small value
            x[s:s + 48 * 25] = np.round(np.median(x[:s]) * 0.4, 3) + rng.normal(0, 0.002, 48 * 25).clip(0)
        elif kind == "spiky_fault":     # intermittent unrealistically high reads
            idx = rng.choice(np.arange(s, n_t), 60, replace=False)
            x[idx] *= rng.uniform(6, 15, 60)
        truth.append({"meter_id": mid, "anomaly_type": kind, "start_date": ts[s].date()})

    long = pd.DataFrame(meters, index=ts).rename_axis("timestamp").reset_index()
    long = long.melt(id_vars="timestamp", var_name="meter_id", value_name="kwh")
    long["kwh"] = long["kwh"].round(3)

    # ---- Inject data-quality issues for Day 2 ----
    N = len(long)
    # random missing reads (~1.5%)
    long.loc[rng.choice(N, int(0.015 * N), replace=False), "kwh"] = np.nan
    # communication outages: blocks of missing data
    for mid in rng.choice(master.meter_id, 15, replace=False):
        rows = long.index[long.meter_id == mid]
        st = int(rng.integers(0, len(rows) - 200))
        long.loc[rows[st:st + int(rng.integers(12, 150))], "kwh"] = np.nan
    # negative and absurd spikes (data errors)
    neg = rng.choice(N, 150, replace=False)
    long.loc[neg, "kwh"] = -long.loc[neg, "kwh"].abs()
    bad = rng.choice(N, 80, replace=False)
    long.loc[bad, "kwh"] = rng.choice([999.999, 9999.0], 80)
    # duplicate rows (re-sent packets)
    dup = long.sample(400, random_state=SEED)
    long = pd.concat([long, dup]).sort_values(["meter_id", "timestamp"], kind="stable").reset_index(drop=True)
    # some missing timestamps entirely (rows dropped)
    long = long.drop(rng.choice(len(long), 3000, replace=False)).reset_index(drop=True)

    truth = pd.DataFrame(truth).sort_values("meter_id")
    return long[["meter_id", "timestamp", "kwh"]], master, truth


# --------------------------------------------------------------------------------------
# 3. Solar weather (hourly, Gwalior, 2025)
# --------------------------------------------------------------------------------------
def solar_weather(rng):
    import pvlib

    ts = pd.date_range("2025-01-01 00:00", "2025-12-31 23:00", freq="h", tz=TZ)
    loc = pvlib.location.Location(LAT, LON, tz=TZ, altitude=211)
    # evaluate at mid-hour for better hourly averages
    cs = loc.get_clearsky(ts + pd.Timedelta(minutes=30), model="ineichen", linke_turbidity=4.0)
    cs.index = ts
    sp = loc.get_solarposition(ts + pd.Timedelta(minutes=30))
    sp.index = ts

    # Daily clear-sky index: monsoon months are cloudy, winter has haze/fog spells
    days = pd.date_range("2025-01-01", "2025-12-31", freq="D")
    mean_kt = np.interp(days.dayofyear, [15, 45, 75, 105, 135, 166, 196, 227, 258, 288, 319, 349],
                        [0.80, 0.86, 0.88, 0.90, 0.86, 0.74, 0.52, 0.50, 0.66, 0.86, 0.85, 0.80])
    day_kt = np.clip(mean_kt + _ar1(len(days), 0.6, 0.12, rng), 0.12, 1.0)
    kt = np.repeat(day_kt, 24)
    # intra-day cloud variability (stronger on partly cloudy days)
    var = 0.25 * (1 - np.abs(2 * kt - 1.1).clip(0, 1))
    kt_h = np.clip(kt + rng.normal(0, 1, len(ts)) * var, 0.05, 1.05)
    ghi = (cs["ghi"].values * kt_h).clip(0)
    dec = pvlib.irradiance.erbs(ghi, sp["zenith"].values, ts)
    dni = np.nan_to_num(dec["dni"]).clip(0)
    dhi = np.nan_to_num(dec["dhi"]).clip(0)

    temp, rh = weather(ts.tz_localize(None), np.random.default_rng(SEED + 11))
    wind = np.clip(2.2 + 1.2 * np.sin(2 * np.pi * (ts.hour - 9) / 24) + rng.normal(0, 0.8, len(ts)), 0.2, None)
    return pd.DataFrame({
        "timestamp": ts.tz_localize(None),
        "ghi_wm2": np.round(ghi, 1), "dni_wm2": np.round(dni, 1), "dhi_wm2": np.round(dhi, 1),
        "temp_air_c": temp, "wind_speed_ms": np.round(wind, 1), "humidity_pct": rh.astype(int),
    })


def main():
    rng = np.random.default_rng(SEED)
    print("Generating regional demand ...")
    regional_demand(rng).to_csv(HERE / "regional_demand_hourly.csv", index=False)

    print("Generating smart meter data (takes ~30 s) ...")
    sm, master, truth = smart_meters(rng)
    sm.to_csv(HERE / "smart_meter_30min.csv.gz", index=False, compression="gzip")
    master.drop(columns="_archetype").to_csv(HERE / "consumer_master.csv", index=False)
    if "--answer-keys" in sys.argv:          # instructor only: python data/generate_datasets.py --answer-keys
        INSTRUCTOR.mkdir(exist_ok=True)
        truth.to_csv(INSTRUCTOR / "anomaly_ground_truth.csv", index=False)
        master[["meter_id", "_archetype"]].rename(columns={"_archetype": "true_archetype"}).to_csv(
            INSTRUCTOR / "consumer_archetypes_answer_key.csv", index=False)

    print("Generating solar weather ...")
    solar_weather(rng).to_csv(HERE / "solar_weather_hourly.csv", index=False)
    print("Done. Files written to", HERE)


if __name__ == "__main__":
    main()
