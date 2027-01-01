import streamlit as st
import pandas as pd

from database import (
    init_db,
    save_expenses,
    get_expenses
)

from ai_processor import process_expense


# Initialize Database
init_db()


# Page Settings
st.set_page_config(
    page_title="Smart Expense Tracker",
    page_icon="🧾",
    layout="wide"
)


# Title
st.title("Smart Expense Tracker")

st.write(
    "Send your expenses using text or receipt images."
)


# Sidebar
st.sidebar.title("Technician Information")

technician = st.sidebar.text_input(
    "Technician Name"
)


# Tabs
chat_tab, dashboard_tab = st.tabs([
    "Expense Chat",
    "Saved Expenses"
])


# Chat Interface
with chat_tab:

    st.header("Submit Your Expense")

    message = st.text_area(
        "Write your expense",
        placeholder="دفعت 120 بنزين"
    )

    images = st.file_uploader(
        "Upload Receipt",
        type=["jpg", "jpeg", "png", "webp"],
        accept_multiple_files=True
    )


    if st.button("Process Expense"):

        if not message.strip() and not images:

            st.warning(
                "Please enter a message or upload a receipt."
            )

        else:

            try:

                with st.spinner("Processing..."):

                    result = process_expense(
                        message,
                        images
                    )

                expenses = result["expenses"]

                clear_expenses = []

                unclear_expenses = []

                for expense in expenses:

                    amount = expense.get("amount")

                    valid = (
                        expense.get("amount_is_clear") is True
                        and isinstance(amount, (int, float))
                        and not isinstance(amount, bool)
                        and amount > 0
                        and expense.get("category") in [
                            "Fuel",
                            "Parking",
                            "Spare Parts",
                            "Meals",
                            "Other"
                        ]
                    )

                    if valid:

                        clear_expenses.append(expense)

                    else:

                        unclear_expenses.append(expense)


                # Save Valid Expenses
                saved = save_expenses(
                    clear_expenses,
                    technician or "Unknown",
                    "Receipt" if images else "Message"
                )


                if saved:

                    st.success(
                        f"{saved} expense(s) saved successfully!"
                    )


                if unclear_expenses:

                    st.warning(
                        "Some amounts are unclear. "
                        "These expenses were not saved."
                    )

                    st.info(
                        result.get(
                            "clarification_question",
                            "Please provide the exact amount."
                        )
                    )


                if not expenses:

                    st.warning(
                        result.get(
                            "processing_note",
                            "No expenses were detected."
                        )
                    )


            except Exception as error:

                st.error(
                    "Something went wrong. "
                    "Please try again."
                )

                st.caption(str(error))


# Dashboard
with dashboard_tab:

    st.header("All Saved Expenses")

    records = get_expenses()

    if records:

        df = pd.DataFrame(records)

        st.dataframe(
            df,
            use_container_width=True,
            hide_index=True
        )

        st.metric(
            "Total Expenses",
            len(df)
        )

        csv = df.to_csv(
            index=False
        ).encode("utf-8-sig")

        st.download_button(
            "Download CSV",
            csv,
            "expenses.csv",
            "text/csv"
        )

    else:

        st.info("No expenses saved yet.")