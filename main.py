# main.py

import streamlit as st
import langchain_helper
import calendar

st.title("Travel Itinerary Planner 🗺️")

st.sidebar.header("Plan Your Perfect Trip")

# --- Standard Inputs ---
destination = st.sidebar.text_input(
    "Where do you want to go?",
    placeholder="e.g., Hampi, Thailand, Goa"
)

month_list = [calendar.month_name[i] for i in range(1, 13)]
month = st.sidebar.selectbox(
    "Which month are you traveling?",
    month_list
)

style_options = ["Adventure & Outdoors", "Relaxing & Leisure", "Historical & Cultural", "Family Fun", "Budget Backpacking"]
travel_style = st.sidebar.selectbox(
    "What's your travel style?",
    style_options
)

# --- NEW: Budget Range Input ---
budget_options = ["💰 Budget-Friendly", "💸 Moderate", "💎 Luxury"]
budget = st.sidebar.select_slider(
    "Select your budget range",
    options=budget_options
)

# --- NEW: Miscellaneous Input ---
other_requests = st.sidebar.text_area(
    "Any specific requests? (e.g., vegetarian food only, interested in photography spots)"
)


# --- Button and Backend Logic ---
if st.sidebar.button("Generate Plan"):
    if destination:
        # --- NEW: Combined, more detailed prompt ---
        input_details = f"""A trip to {destination} in {month}.
        Travel Style: {travel_style}.
        Budget: {budget}.
        Other Requests: {other_requests if other_requests else "None"}."""

        st.info("Generating your personalized plan...")

        response = langchain_helper.generate_travel_itinerary(input_details)

        st.header(response['trip_title'].strip())
        
        st.markdown("---")
        st.subheader("Your 3-Day Itinerary")
        st.markdown(response['itinerary_plan'])

    else:
        st.sidebar.warning("Please enter a destination to start!")