
import streamlit as st
import calendar
import os
from datetime import date
from festivals import festivals

st.set_page_config(
    page_title="Smart Calendar AI",
    page_icon="📅",
    layout="wide"
)
st.title("📅 Smart Calendar AI")
st.subheader("AI-Powered Festival Calendar & Data Analytics Dashboard")

st.markdown("---")

# Dashboard Sidebar

st.sidebar.title("📅 Smart Calendar AI")

st.sidebar.write("Welcome to the Festival Dashboard")

st.sidebar.markdown("---")

st.sidebar.info(
    "Explore festivals, search events, "
    "view statistics and download data."
)


st.title("📅 SMART CALENDAR AI")
st.subheader("Your Smart Monthly Calendar")
st.write("Manage your Events and Indian Festivals.")

today = date.today()

col1, col2 = st.columns(2)

with col1:
    year = st.selectbox(
        "Select Year",
        list(range(2025, 2036)),
        index=today.year - 2025
    )

with col2:
    month = st.selectbox(
        "Select Month",
        list(range(1, 13)),
        format_func=lambda x: calendar.month_name[x],
        index=today.month - 1
    )

# Dashboard Overview Metrics

st.divider()
st.header("📊 Dashboard Overview")

total_festivals = len(festivals)

total_categories = len(set(
    event["category"] for event in festivals
))

col1, col2, col3 = st.columns(3)

col1.metric("🎉 Total Festivals", total_festivals)
col2.metric("🏷️ Total Categories", total_categories)
index=(today.month - 1)
col3.metric("📅 Selected Year", year)

# Dashboard Welcome Section

st.success(
    "Welcome to Smart Calendar AI! "
    "Explore festivals and analyze festival data."
)

st.header(f"📆 {calendar.month_name[month]} {year}")

cal = calendar.monthcalendar(year, month)
days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

if "selected_date" not in st.session_state:
    st.session_state.selected_date = None

# Weekday headings
cols = st.columns(7)

for col, day_name in zip(cols, days):
    col.markdown(f"**{day_name}**")


# Clickable calendar dates with festival highlighting

for week in cal:
    cols = st.columns(7)

    for col, day in zip(cols, week):

        if day == 0:
            col.write(" ")

        else:
            current_date = date(year, month, day)

            event_today = any(
                event["date"] == current_date
                for event in festivals
            )

            button_label = f"🎉 {day}" if event_today else str(day)

            with col:
                if st.button(
                    button_label,
                    key=f"date_{year}_{month}_{day}",
                    use_container_width=True
                ):
                    st.session_state.selected_date = current_date


# Selected date information
st.divider()
st.header("🎉 Selected Date Details")

selected_date = st.session_state.selected_date

if selected_date is not None:

    if selected_date.year == year and selected_date.month == month:

        categories = ["All"] + sorted(set(
            event["category"] for event in festivals
        ))

        selected_category = st.selectbox(
            "Filter by Category",
            categories
        )

        selected_events = [
            event for event in festivals
            if event["date"] == selected_date
            and (
                selected_category == "All"
                or event["category"] == selected_category
            )
        ]

        if selected_events:
            for event in selected_events:
                st.subheader(event["name"])
                st.write("🏷️ Category:", event["category"])
                st.write("📖 Festival Information:")
                st.info(event["description"])

                photo_path = event["photo"]

                if os.path.exists(photo_path):
                    st.image(photo_path, width=350)
                else:
                    st.warning("Photo not found: " + photo_path)

        else:
            st.info("No festival or event available on this date.")

    else:
        st.info("Please select a date from the current month.")

else:
    st.info("Click any date in the calendar to view its details.")

# Search Festival by Name

st.divider()
st.header("🔎 Search Festival")

search_name = st.text_input("Enter Festival Name")

if search_name:

    matching_festivals = [
        event for event in festivals
        if search_name.lower() in event["name"].lower()
    ]

    if matching_festivals:

        for event in matching_festivals:

            st.subheader(event["name"])
            st.write("🏷️ Category:", event["category"])
            st.write("📅 Date:", event["date"])
            st.write("📖 Festival Information:")
            st.info(event["description"])

            photo_path = event["photo"]

            if os.path.exists(photo_path):
                st.image(photo_path, width=350)
            else:
                st.warning("Photo not found: " + photo_path)

    else:
        st.warning("No festival found.")

# Festival Statistics Dashboard

st.divider()
st.header("📊 Festival Statistics")

total_festivals = len(festivals)

total_categories = len(set(
    event["category"] for event in festivals
))

col1, col2 = st.columns(2)

with col1:
    st.metric("Total Festivals", total_festivals)

with col2:
    st.metric("Total Categories", total_categories)

category_counts = {}

for event in festivals:
    category = event["category"]

    if category not in category_counts:
        category_counts[category] = 0

    category_counts[category] += 1

st.subheader("Category-wise Festival Count")

st.bar_chart(category_counts)

# Monthly Festival Analysis

st.divider()
st.header("📅 Monthly Festival Analysis")

monthly_counts = {}

for event in festivals:
    month_name = event["date"].strftime("%B")

    if month_name not in monthly_counts:
        monthly_counts[month_name] = 0

    monthly_counts[month_name] += 1

st.subheader("Month-wise Festival Count")

st.bar_chart(monthly_counts)

# Festival Category Pie Chart

st.divider()
st.header("📊 Festival Category Distribution")

category_counts = {}

for event in festivals:
    category = event["category"]

    if category not in category_counts:
        category_counts[category] = 0

    category_counts[category] += 1

st.subheader("Category-wise Festival Distribution")

st.bar_chart(category_counts)

# Festival Data Table

st.divider()
st.header("📋 Festival Data Table")

import pandas as pd

festival_data = []

for event in festivals:
    festival_data.append({
        "Festival Name": event["name"],
        "Date": event["date"],
        "Category": event["category"]
    })

df = pd.DataFrame(festival_data)

st.dataframe(df, use_container_width=True)

# Festival Category Pie Chart

st.divider()
st.header("📊 Festival Category Distribution")

category_counts = {}

for event in festivals:
    category = event["category"]

    if category not in category_counts:
        category_counts[category] = 0

    category_counts[category] += 1

st.subheader("Category-wise Festival Distribution")

st.bar_chart(category_counts)

# Download Festival Data

st.divider()
st.header("⬇️ Download Festival Data")

csv_data = df.to_csv(index=False).encode("utf-8")

st.download_button(
    label="Download CSV File",
    data=csv_data,
    file_name="festival_data.csv",
    mime="text/csv"
)

# AI Festival Suggestions

st.divider()
st.header("🤖 AI Festival Suggestions")

st.write(
    "Explore festival suggestions based on your festival calendar."
)

for event in festivals[:5]:
    st.info(
        f"Suggested Festival: {event['name']} - "
        f"{event['category']}"
    )

# Footer

st.divider()
st.caption("Smart Calendar AI | Python Data Analytics Project")

