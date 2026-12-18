"""
pages/3_Manage.py - Week 11: add, edit and delete rows.
"""

import pandas as pd
import streamlit as st

from app_model.db import connect_database
from app_model.records import add_record, delete_record, get_all_records, get_columns, update_record
from app_model.session import require_login

st.set_page_config(page_title="Manage", layout="wide")
require_login()

st.title("Manage the data")
conn = connect_database()

df = get_all_records(conn)
if df.empty:
    st.info("No data. Restore from the CSV using the reset instructions in README.md.")
    conn.close()
    st.stop()

columns = get_columns(conn)
is_number = {c: pd.api.types.is_numeric_dtype(df[c]) for c in columns}

add_tab, edit_tab, delete_tab = st.tabs(["Add a row", "Edit a value", "Delete a row"])

with add_tab:
    demo = st.checkbox("Prefill a fictional practice row")
    sample = {"time": "2026-11-01 12:00:00", "place": "PRACTICE ONLY",
              "mag_type": "mb", "mag": 4.9, "depth_km": 10.0,
              "significance": 0.0, "tsunami": 0.0} if demo else {}
    with st.form("add_form"):
        values = {}
        for column in columns:
            if is_number[column]:
                values[column] = st.number_input(column, value=sample.get(column, 0.0), key=f"numeric_{column}_{demo}")
            else:
                values[column] = st.text_input(column, value=sample.get(column, ""), key=f"text_{column}_{demo}")
        if st.form_submit_button("Add row"):
            add_record(conn, values)
            added_id = conn.execute("SELECT last_insert_rowid()").fetchone()[0]
            st.success(f"Row added. Its row_id is {added_id}.")

with edit_tab:
    row_id = st.number_input("row_id (shown on the Data page)", min_value=1, step=1, key="edit_id")
    column = st.selectbox("Column to change", columns, key="edit_col")
    if is_number[column]:
        new_value = st.number_input("New value", value=0.0, key="edit_number")
    else:
        new_value = st.text_input("New value", key="edit_text")
    if st.button("Save change"):
        if update_record(conn, int(row_id), column, new_value):
            st.success("Updated.")
        else:
            st.error("No row has that id.")

with delete_tab:
    delete_id = st.number_input("row_id of the row to delete", min_value=1, step=1, key="delete_id")
    sure = st.checkbox("Yes, delete it for good")
    if st.button("Delete row", disabled=not sure):
        if delete_record(conn, int(delete_id)):
            st.success("Deleted.")
        else:
            st.error("No row has that id.")

conn.close()
