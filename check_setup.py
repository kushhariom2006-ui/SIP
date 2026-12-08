"""Run this once before Day 1:   python check_setup.py
It checks that every library and data file the course needs is available."""
import importlib
import sys
from pathlib import Path

print(f"Python {sys.version.split()[0]}", "OK" if sys.version_info >= (3, 9) else "-> please use Python 3.9 or newer")
ok = True
for mod, pip_name in [("numpy", "numpy"), ("pandas", "pandas"), ("matplotlib", "matplotlib"), ("plotly", "plotly"),
                      ("statsmodels", "statsmodels"), ("sklearn", "scikit-learn"), ("pandapower", "pandapower"),
                      ("pvlib", "pvlib"), ("streamlit", "streamlit"), ("numba", "numba (optional)")]:
    try:
        m = importlib.import_module(mod)
        print(f"  {pip_name:<20} {getattr(m, '__version__', 'installed')}")
    except ImportError:
        print(f"  {pip_name:<20} MISSING  ->  pip install {pip_name.split()[0]}")
        ok = ok and "optional" in pip_name

data = Path(__file__).resolve().parent / "data"
for f in ["regional_demand_hourly.csv", "smart_meter_30min.csv.gz", "consumer_master.csv", "solar_weather_hourly.csv"]:
    exists = (data / f).exists()
    ok = ok and exists
    print(f"  data/{f:<30} {'found' if exists else 'MISSING -> run: python data/generate_datasets.py'}")

if ok:
    import pandapower as pp
    import pandapower.networks as pn
    net = pn.case14()
    pp.runpp(net)
    print(f"  pandapower test power flow: OK (IEEE 14-bus, losses {net.res_line.pl_mw.sum():.2f} MW)")
print("\nAll set - see you on Day 1!" if ok else "\nPlease fix the items marked MISSING.")
