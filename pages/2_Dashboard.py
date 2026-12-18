"""Practice extension of the lecturer's Week 11 Dashboard page."""

from contextlib import closing
import streamlit as st

from app_model.db import connect_database
from app_model.magnitude import MagnitudeFilter
from app_model.records import get_all_records
from app_model.session import require_login

st.set_page_config(page_title="Quake Watch | Dashboard", layout="wide")
require_login()
st.title("Earthquake dashboard")
st.caption("Quake Watch  /  Local data  /  Changes on Manage affect these counts.")

with closing(connect_database()) as conn:
    records = get_all_records(conn)

# Every widget change reruns this script. The original table is untouched.
minimum = st.sidebar.slider("Minimum magnitude", 0.0, 10.0, 2.5, 0.1)
rule = MagnitudeFilter(minimum)
selected = rule.select(records)

types = sorted(records["mag_type"].dropna().unique().tolist())
chosen = st.sidebar.multiselect("Magnitude types", types, default=types)
selected = selected[selected["mag_type"].isin(chosen)]

if selected.empty:
    st.info("No events match. Lower the minimum or select more types.")
    st.stop()

left, middle, right = st.columns(3)
left.metric("Matching events", f"{len(selected)} of {len(records)}")
middle.metric("Average magnitude", f"{selected['mag'].mean():.2f}")
right.metric("Largest magnitude", f"{selected['mag'].max():.2f}")

st.subheader("Events by magnitude type")
counts = selected["mag_type"].value_counts().rename("Events")
st.bar_chart(counts, color="#08766E", height=260)
st.subheader("Largest events in this selection")
st.dataframe(selected.nlargest(5, "mag")[["place", "time", "mag", "depth_km"]],
             hide_index=True)
