import streamlit as st, pandas as pd, numpy as np, plotly.express as px
from pathlib import Path

# Set the page title and make the layout wide
st.set_page_config(page_title="Traffic Accidents Dashboard", layout="wide")

@st.cache_data
def load_data(src):
    # Read the csv into a dataframe
    df = pd.read_csv(src)

    # Normalize common column names
    colmap = {
        "crash_date":"crash_date","crash_time":"crash_time","day_of_week":"day_of_week","hour":"hour","month":"month",
        "injuries_total":"injuries_total","fatalities_total":"fatalities_total","roadway_surface_cond":"roadway_surface_cond",
        "lighting_condition":"lighting_condition","crash_type":"crash_type","num_units":"num_units",
        "primary_contributory_cause":"primary_contributory_cause","intersection_related":"intersection_related",
        "latitude":"latitude","longitude":"longitude","weather":"weather"
    }
    # If the csv uses many underscores or capitalization, try different versions of each name.
    alt = {k:[v, v.upper(), v.lower(), v.replace("_","").upper()] for k,v in colmap.items()}
    for k, cands in alt.items():
        for c in cands:
            if c in df.columns:
                colmap[k]=c; break
    df = df.rename(columns={colmap[k]:k for k in colmap if colmap[k] in df.columns})

    # Build year and month from crash_date
    if "crash_date" in df:
        raw = df["crash_date"].astype(str)
        dt = pd.to_datetime(raw, format="%m/%d/%Y %I:%M:%S %p", errors="coerce")
        if dt.isna().any():
            dt2 = pd.to_datetime(raw, errors="coerce")
            dt = dt.fillna(dt2)
        df["crash_date"] = dt
        if "crash_year" in df and df["crash_year"].notna().any():
            df["year"] = pd.to_numeric(df["crash_year"], errors="coerce")
        else:
            df["year"]=df["crash_date"].dt.year
        if "month" not in df or df["month"].isna().all():
            df["month"]=df["crash_date"].dt.month

    # Basic type cleanups for commonly used numeric and boolean fields
    if "hour" in df: df["hour"]=pd.to_numeric(df["hour"], errors="coerce").fillna(0).astype(int)
    if "num_units" in df: df["num_units"]=pd.to_numeric(df["num_units"], errors="coerce")
    if "injuries_total" in df: df["injuries_total"]=pd.to_numeric(df["injuries_total"], errors="coerce").fillna(0)
    if "intersection_related" in df:
        s = df["intersection_related"].astype(str).str.strip().str.upper().map({"Y":True,"YES":True,"TRUE":True,"1":True,"T":True})
        df["intersection_related"] = s.where(s.notna(), False).astype(bool)
    return df

def default_csv_path():
    here = Path(__file__).parent
    p = here / "traffic_accidents.csv"
    return str(p) if p.exists() else ""

# Sidebar area explaining where the data comes from and offering an uploader
csv_path = default_csv_path()
st.sidebar.write(f"CSV source: {csv_path or 'use uploader below'}")

# Load the data either from the known path or from the uploaded file
if csv_path:
    df = load_data(csv_path)
else:
    up = st.sidebar.file_uploader("Upload traffic_accidents.csv", type=["csv"])
    if up is None:
        st.stop()
    df = load_data(up)

def pick(label, options, key):
    opts = sorted([o for o in pd.Series(options).dropna().unique()])
    sel = st.sidebar.multiselect(label, opts, key=key)
    return sel if sel else opts

# Sidebar global filters that persist across all tabs
years = pick("Year", df["year"] if "year" in df else [], "fy")
months = pick("Month", df["month"] if "month" in df else [], "fm")
dows = pick("Day of week", df["day_of_week"] if "day_of_week" in df else [], "fd")
wea = pick("Weather", df["weather"] if "weather" in df else [], "fw")
lig = pick("Lighting", df["lighting_condition"] if "lighting_condition" in df else [], "fl")
surf = pick("Surface", df["roadway_surface_cond"] if "roadway_surface_cond" in df else [], "fs")
intr = st.sidebar.selectbox("Intersection", ["All","Yes","No"], index=0)

# Apply the chosen filters to create the working dataframe f
f = df.copy()
if "year" in f and len(years): f=f[f["year"].isin(years)]
if "month" in f and len(months): f=f[f["month"].isin(months)]
if "day_of_week" in f and len(dows): f=f[f["day_of_week"].isin(dows)]
if "weather" in f and len(wea): f=f[f["weather"].isin(wea)]
if "lighting_condition" in f and len(lig): f=f[f["lighting_condition"].isin(lig)]
if "roadway_surface_cond" in f and len(surf): f=f[f["roadway_surface_cond"].isin(surf)]
if intr!="All" and "intersection_related" in f: f=f[f["intersection_related"]==(intr=="Yes")]

def show(fig):
    st.plotly_chart(fig, config={"responsive": True})

# App layout and tabs
st.title("Traffic Accidents Dashboard")
tabs = st.tabs(["Overview", "When do crashes happen?", "Severity and Conditions", "Contributors and Locations", "Answers"])

# KPI cards and quick summary tables
with tabs[0]:
    c1,c2,c3,c4 = st.columns(4)
    tot = int(len(f))
    inj = int(f["injuries_total"].sum()) if "injuries_total" in f else 0
    avg_inj = (inj/tot) if tot else 0
    pct_int = (100 * f["intersection_related"].mean()) if "intersection_related" in f and len(f) else 0
    c1.metric("Total crashes", f"{tot:,}")
    c2.metric("Total injuries", f"{inj:,}")
    c3.metric("Average injuries per crash", f"{avg_inj:.2f}")
    c4.metric("Percent intersection related", f"{pct_int:.1f}%")
    st.subheader("Crashes by day of week")
    if "day_of_week" in f:
        day_tbl = f.groupby("day_of_week").size().sort_values(ascending=False).rename("crashes").to_frame()
        st.dataframe(day_tbl.style.highlight_max(axis=0), width="stretch")
    st.subheader("Crashes by month")
    if "month" in f:
        mon_tbl = f.groupby("month").size().sort_values(ascending=False).rename("crashes").to_frame()
        st.dataframe(mon_tbl.style.highlight_max(axis=0), width="stretch")

# Timing
with tabs[1]:
    if "day_of_week" in f:
        gd = f.groupby("day_of_week").size().sort_values(ascending=False)
        top_day = gd.index[0] if len(gd) else "N/A"
        st.subheader(f"Crashes by day of week. Highest day: {top_day}")
        fig = px.bar(gd, x=gd.index, y=gd.values, labels={"x":"Day of week","y":"Crashes"}, text=gd.values)
        fig.update_traces(textposition="outside")
        fig.update_layout(xaxis={'categoryorder':'total descending'})
        show(fig)

    if {"hour","day_of_week"}.issubset(f.columns):
        st.subheader("Heatmap of crashes by hour and day")
        piv = f.pivot_table(index="day_of_week", columns="hour", values="injuries_total", aggfunc="size", fill_value=0)
        fig = px.imshow(piv, aspect="auto", labels=dict(x="Hour", y="Day of week", color="Crashes"))
        if len(piv):
            idx = piv.stack().idxmax()
            fig.add_annotation(x=idx[1], y=list(piv.index).index(idx[0]), text=f"Peak: {idx[0]} at {idx[1]}:00", showarrow=True)
        show(fig)

    if "month" in f:
        st.subheader("Crashes by month over time")
        if "year" in f and f["year"].nunique()>1:
            g = f.groupby(["year","month"]).size().reset_index(name="crashes")
            fig = px.line(g, x="month", y="crashes", color="year", markers=True)
        else:
            g = f.groupby("month").size().reset_index(name="crashes")
            fig = px.line(g, x="month", y="crashes", markers=True)
        if len(g):
            mx = g.iloc[g["crashes"].idxmax()]; mn = g.iloc[g["crashes"].idxmin()]
            fig.add_annotation(x=mx["month"], y=mx["crashes"], text="Peak", showarrow=True)
            fig.add_annotation(x=mn["month"], y=mn["crashes"], text="Trough", showarrow=True)
        show(fig)

# Severity and conditions
with tabs[2]:
    if {"injuries_total","roadway_surface_cond"}.issubset(f.columns):
        st.subheader("Injuries per crash by roadway surface")
        fig = px.box(f, x="roadway_surface_cond", y="injuries_total", points="outliers")
        show(fig)
        med = f.groupby("roadway_surface_cond")["injuries_total"].median().sort_values(ascending=False)
        if len(med): st.caption(f"Highest median injuries on {med.index[0]}")

    if {"crash_type","lighting_condition"}.issubset(f.columns):
        st.subheader("Crash type distribution within lighting conditions")
        ct = f.groupby(["lighting_condition","crash_type"]).size().reset_index(name="n")
        ct["pct"] = ct.groupby("lighting_condition")["n"].transform(lambda s: s/s.sum()*100)
        fig = px.bar(ct, x="lighting_condition", y="pct", color="crash_type", barmode="stack", text=ct["pct"].round(1).astype(str)+"%")
        show(fig)
        st.caption("Within each lighting condition, bars show percent mix of crash types.")

    if {"num_units","injuries_total"}.issubset(f.columns):
        st.subheader("Units involved versus injuries")
        fig = px.scatter(f, x="num_units", y="injuries_total")
        try:
            import statsmodels.api as sm
            fig = px.scatter(f, x="num_units", y="injuries_total", trendline="ols")
        except Exception:
            g=f[["num_units","injuries_total"]].dropna()
            if len(g)>1:
                k,b=np.polyfit(g["num_units"], g["injuries_total"],1)
                xs=np.linspace(g["num_units"].min(), g["num_units"].max(), 50)
                fig.add_traces(px.line(x=xs, y=k*xs+b).data)
        show(fig)
        st.caption("Trend suggests whether multiple units are associated with higher injuries.")

# Contributors and locations
with tabs[3]:
    if "primary_contributory_cause" in f:
        st.subheader("Top ten primary contributory causes")
        cts = f["primary_contributory_cause"].value_counts().head(10)
        if len(cts): st.caption(f"Top cause: {cts.index[0]}")
        fig = px.bar(cts.sort_values(), x=cts.sort_values().values, y=cts.sort_values().index, orientation="h", labels={"x":"Crashes","y":"Cause"})
        show(fig)

    if "intersection_related" in f:
        st.subheader("Intersection share")
        pie = f["intersection_related"].map({True:"Intersection", False:"Non-intersection"}).value_counts().rename_axis("type").reset_index(name="n")
        fig = px.pie(pie, names="type", values="n", hole=.4)
        fig.update_traces(textposition="inside", textinfo="percent+label")
        show(fig)
        p = 100 * f["intersection_related"].mean()
        st.caption(f"{p:.1f} percent of crashes are intersection related.")

# Answers
with tabs[4]:
    st.subheader("Required answers based on current filters")
    ans = {}
    if "day_of_week" in f:
        s=f["day_of_week"].value_counts()
        if len(s): ans["Day with most crashes"]=s.idxmax()
    if {"day_of_week","hour"}.issubset(f.columns):
        piv=f.pivot_table(index="day_of_week", columns="hour", values="injuries_total", aggfunc="size", fill_value=0)
        if len(piv):
            d,h = piv.stack().idxmax()
            ans["Peak hours"]=f"{d} around {h}:00"
    if "month" in f:
        g=f.groupby("month").size()
        if len(g): ans["Seasonality"]=f"Peak month {g.idxmax()}, lowest {g.idxmin()}"
    if {"injuries_total","roadway_surface_cond"}.issubset(f.columns):
        med=f.groupby("roadway_surface_cond")["injuries_total"].median().sort_values(ascending=False)
        if len(med): ans["Highest median severity"]=med.index[0]
    if "lighting_condition" in f and "crash_type" in f:
        ct=f.groupby(["lighting_condition","crash_type"]).size().groupby(level=0).apply(lambda s:(s/s.sum()*100).round(1))
        try:
            day_top=ct.xs("DAYLIGHT", level=0).sort_values(ascending=False).index[0]
        except Exception:
            try:
                day_top=ct.xs("Daylight", level=0).sort_values(ascending=False).index[0]
            except Exception:
                day_top=None
        try:
            dark_top=ct.xs("DARKNESS", level=0).sort_values(ascending=False).index[0]
        except Exception:
            try:
                dark_top=ct.xs("Darkness", level=0).sort_values(ascending=False).index[0]
            except Exception:
                dark_top=None
        if day_top or dark_top:
            ans["Lighting mix"]=f"Daylight top: {day_top or 'n/a'}; Darkness top: {dark_top or 'n/a'}"
    if "intersection_related" in f:
        p=100*f["intersection_related"].mean()
        ans["Intersection share"]=f"{p:.1f}%"
    if "primary_contributory_cause" in f:
        c=f["primary_contributory_cause"].value_counts()
        if len(c): ans["Top primary contributory cause"]=c.index[0]

    ans_df = pd.DataFrame({"Question": list(ans.keys()), "Answer": [str(v) for v in ans.values()]})
    st.dataframe(ans_df, width="stretch")
