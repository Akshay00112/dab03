
import streamlit as st
import pandas as pd

# ---------------- PAGE CONFIGURATION ----------------

st.set_page_config(
    page_title="Expense Tracker",
    page_icon="💰",
    layout="wide"
)

# ---------------- CUSTOM CSS ----------------

st.markdown("""
<style>
    .stApp {
        background-color: #F4F7FB;
    }

    .main-title {
        font-size: 35px;
        font-weight: 800;
        color: #172554;
    }

    .subtitle {
        color: #64748B;
        font-size: 16px;
    }

    .metric-card {
        background: white;
        padding: 22px;
        border-radius: 15px;
        border: 1px solid #E2E8F0;
        box-shadow: 0px 3px 12px rgba(0,0,0,0.04);
    }

    .metric-label {
        color: #64748B;
        font-size: 14px;
    }

    .metric-value {
        color: #172554;
        font-size: 27px;
        font-weight: bold;
    }

    .section-title {
        color: #172554;
        font-size: 22px;
        font-weight: 700;
    }

    div.stButton > button {
        border-radius: 9px;
        height: 42px;
        font-weight: 600;
    }

</style>
""", unsafe_allow_html=True)


# ---------------- SESSION STATE ----------------

if "expenses" not in st.session_state:
    st.session_state.expenses = []

if "budget" not in st.session_state:
    st.session_state.budget = 10000


# ---------------- SIDEBAR ----------------

with st.sidebar:

    st.title("💰 Expense Tracker")

    st.write("Manage your money smartly.")

    st.divider()

    st.subheader("💵 Set Your Budget")

    budget = st.number_input(
        "Enter your total budget",
        min_value=0.0,
        value=float(st.session_state.budget),
        step=500.0
    )

    st.session_state.budget = budget

    st.divider()

    st.caption("Personal Finance Management")


# ---------------- CALCULATIONS ----------------

expenses = st.session_state.expenses

total_expense = sum(
    expense["amount"] for expense in expenses
)

remaining = budget - total_expense

if budget > 0:
    progress = min(total_expense / budget, 1.0)
else:
    progress = 0.0


# ---------------- HEADER ----------------

st.markdown(
    '<div class="main-title">Expense Dashboard 📊</div>',
    unsafe_allow_html=True
)

st.markdown(
    '<div class="subtitle">Track your spending and manage your budget efficiently.</div>',
    unsafe_allow_html=True
)

st.write("")


# ---------------- METRIC CARDS ----------------

col1, col2, col3 = st.columns(3)

with col1:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">💰 Total Budget</div>
        <div class="metric-value">₹{budget:,.2f}</div>
    </div>
    """, unsafe_allow_html=True)

with col2:
    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">💸 Total Expenses</div>
        <div class="metric-value">₹{total_expense:,.2f}</div>
    </div>
    """, unsafe_allow_html=True)

with col3:
    remaining_color = "#16A34A" if remaining >= 0 else "#DC2626"

    st.markdown(f"""
    <div class="metric-card">
        <div class="metric-label">💵 Remaining Budget</div>
        <div class="metric-value" style="color:{remaining_color}">
            ₹{remaining:,.2f}
        </div>
    </div>
    """, unsafe_allow_html=True)


st.write("")


# ---------------- BUDGET PROGRESS ----------------

st.markdown(
    '<div class="section-title">Budget Overview</div>',
    unsafe_allow_html=True
)

if budget > 0:

    st.progress(progress)

    st.write(
        f"**{(total_expense / budget) * 100:.1f}%** of your budget has been used."
    )

    if remaining < 0:
        st.error(
            f"Budget exceeded by ₹{abs(remaining):,.2f}"
        )
    elif remaining == 0:
        st.warning("Your entire budget has been used.")
    else:
        st.success(
            f"Good! You have ₹{remaining:,.2f} remaining."
        )

else:
    st.warning("Please enter a budget greater than zero.")

st.divider()


# ---------------- TABS ----------------

tab1, tab2, tab3 = st.tabs([
    "➕ Add Expense",
    "📋 View Expenses",
    "📊 Analytics"
])


# ==================================================
# TAB 1: ADD EXPENSE
# ==================================================

with tab1:

    st.markdown(
        '<div class="section-title">Add New Expense</div>',
        unsafe_allow_html=True
    )

    st.write("Enter your expense details below.")

    with st.form("expense_form"):

        category = st.selectbox(
            "Select Expense Category",
            [
                "Food",
                "Travel",
                "Shopping",
                "Education",
                "Entertainment",
                "Healthcare",
                "Bills",
                "Other"
            ]
        )

        amount = st.number_input(
            "Expense Amount (₹)",
            min_value=0.0,
            step=100.0
        )

        submitted = st.form_submit_button(
            "➕ Add Expense",
            use_container_width=True
        )

        if submitted:

            if amount <= 0:
                st.error("Amount should be greater than zero.")

            else:

                expense = {
                    "category": category,
                    "amount": amount
                }

                st.session_state.expenses.append(expense)

                st.success("Expense added successfully!")

                st.rerun()


# ==================================================
# TAB 2: VIEW AND DELETE EXPENSES
# ==================================================

with tab2:

    st.markdown(
        '<div class="section-title">Your Expense History</div>',
        unsafe_allow_html=True
    )

    if len(expenses) == 0:

        st.info("No expenses available. Add your first expense!")

    else:

        df = pd.DataFrame(expenses)

        df.index = range(1, len(df) + 1)

        df.index.name = "No."

        df = df.rename(columns={
            "category": "Category",
            "amount": "Amount (₹)"
        })

        st.dataframe(
            df,
            use_container_width=True
        )

        st.write("")

        st.subheader("Delete an Expense")

        expense_options = {
            f"{i+1}. {expense['category']} - ₹{expense['amount']:,.2f}": i
            for i, expense in enumerate(expenses)
        }

        selected_expense = st.selectbox(
            "Select expense to delete",
            list(expense_options.keys())
        )

        if st.button("🗑️ Delete Expense", use_container_width=True):

            index = expense_options[selected_expense]

            deleted = st.session_state.expenses.pop(index)

            st.success(
                f"{deleted['category']} expense deleted successfully!"
            )

            st.rerun()


# ==================================================
# TAB 3: ANALYTICS
# ==================================================

with tab3:

    st.markdown(
        '<div class="section-title">Expense Analytics</div>',
        unsafe_allow_html=True
    )

    if len(expenses) == 0:

        st.info("Add expenses to see your analytics.")

    else:

        df = pd.DataFrame(expenses)

        # Category-wise calculation

        category_data = df.groupby(
            "category"
        )["amount"].sum()

        col1, col2 = st.columns(2)

        with col1:

            st.subheader("Expense by Category")

            st.bar_chart(category_data)

        with col2:

            st.subheader("Spending Distribution")

            st.pie_chart(category_data)

        st.divider()

        st.subheader("Category-wise Summary")

        summary = category_data.reset_index()

        summary.columns = [
            "Category",
            "Total Amount (₹)"
        ]

        st.dataframe(
            summary,
            use_container_width=True,
            hide_index=True
        )


# ---------------- FOOTER ----------------

st.divider()

st.markdown(
    """
    <div style="text-align:center; color:#64748B; padding:10px;">
        💙 Expense Tracker | Manage Your Money, Manage Your Future
    </div>
    """,
    unsafe_allow_html=True
)
