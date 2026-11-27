import streamlit as st
import pandas as pd

st.set_page_config(page_title="Daily Budget")

st.header("Daily Budget")
st.caption("Calculator")
st.subheader("Keti's day")
st.text("Calculate your daily budget")

if "expenses" not in st.session_state:
    st.session_state.expenses = []

with st.form("expense_form", clear_on_submit=True):
    expense_name = st.text_input("Expense name")
    amount = st.number_input("Amount", min_value=0.0)
    category = st.selectbox("Category",
        ["Food", "Transport", "Drink", "Other"]
    )
    add_button = st.form_submit_button("Add cost")

if add_button:
    if expense_name.strip():
        st.session_state.expenses.append({
            "Expense name": expense_name,
            "Amount": amount,
            "Category": category
        })
        st.success("Cost added")
    else:
        st.warning("Enter a cost name")


if st.button("Clear all expenses"):
    st.session_state.expenses.clear()

#
if st.session_state.expenses:
    df = pd.DataFrame(st.session_state.expenses)

    selected_category = st.selectbox(
        "Filter by category",
        ["All"] + sorted(df["Category"].unique().tolist())
    )

    if selected_category == "All":
        filtered_df = df
    else:
        filtered_df = df[df["Category"] == selected_category]

    st.dataframe(filtered_df, use_container_width=True)

    total = df["Amount"].sum()
    expense_count = len(df)
else:
    st.info("No expenses have been added yet.")

    total = 0
    expense_count = 0

with st.sidebar:
    st.subheader("Summary")
    st.metric("Total amount", f"{total:.2f} GEL")
    st.metric("Number of expenses", expense_count)