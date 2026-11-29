"""
NOURISH: Personalised Nutrition & Lifestyle Companion
Main Application Entry Point (Streamlit Frontend)

Run locally using:
    streamlit run app.py
"""
import sys
import os
from pathlib import Path
import streamlit as st

# Configure Path
BASE_DIR = Path(__file__).resolve().parent
if str(BASE_DIR) not in sys.path:
    sys.path.insert(0, str(BASE_DIR))

# Streamlit Page Configuration
st.set_page_config(
    page_title="NOURISH — Personalised Nutrition & Lifestyle Companion",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Imports from modular architecture
from database import init_db, get_companion, get_user_by_id
from utils.seed_data import seed_database
from utils.ui_components import get_custom_css, load_svg, clean_html
from modules.auth import init_session_state, render_auth_page, render_profile_editor, logout_user
from modules.dashboard import render_home_dashboard
from modules.food_diary import render_food_diary
from modules.photo_logger import render_photo_logger
from modules.mood_engine import render_mood_to_meal
from modules.restaurant_discovery import render_restaurant_discovery
from modules.smart_swaps import render_smart_swaps
from modules.companion import render_companion_page
from modules.garden import render_garden_page
from modules.food_passport import render_food_passport
from modules.budget_mode import render_budget_mode
from modules.fridge_detective import render_fridge_detective
from modules.lifestyle import render_lifestyle_tracker
from modules.mystery_meal import render_mystery_meal
from modules.premium import render_premium_page

def main():
    # 1. Initialize Database & Session State
    init_db()
    seed_database()
    init_session_state()

    # 2. Inject Custom Nourish CSS Design System
    st.markdown(get_custom_css(), unsafe_allow_html=True)

    # 3. Authentication Boundary
    if not st.session_state["logged_in"]:
        # Show Top Botanical Logo
        logo_svg = load_svg("logo.svg")
        st.markdown(clean_html(f"""
        <div style="max-width: 320px; margin: 20px auto 10px auto;">
            {logo_svg}
        </div>
        """), unsafe_allow_html=True)

        render_auth_page()
        return

    # 4. Authenticated Navigation Bar (Sidebar)
    user_id = st.session_state["user_id"]
    companion = get_companion(user_id)
    user = get_user_by_id(user_id)
    is_premium = bool(user.get("is_premium", 0))

    with st.sidebar:
        # App Logo in Sidebar
        logo_svg = load_svg("logo.svg")
        st.markdown(f"<div style='margin-bottom: 12px;'>{logo_svg}</div>", unsafe_allow_html=True)

        # Companion Mini-Pill Badge
        companion_icon = "🌱"
        st.markdown(clean_html(f"""
        <div style="
            background: #FFFFFF;
            border: 1.5px solid #CCD5AE;
            border-radius: 14px;
            padding: 10px 14px;
            margin-bottom: 16px;
            display: flex;
            align-items: center;
            justify-content: space-between;
        ">
            <div>
                <b style="color: #283618; font-size: 13.5px;">{companion['name']}</b>
                <div style="font-size: 11px; color: #588157; font-weight: 700;">Level {companion['level']} Companion</div>
            </div>
            <span style="font-size: 22px;">{companion_icon}</span>
        </div>
        """), unsafe_allow_html=True)

        # Navigation Options
        nav_options = [
            "🏡 Home Dashboard",
            "🥗 Food Diary",
            "📸 Photo Food Vision",
            "💭 Mood-to-Meal Engine",
            "🍜 Discover Restaurants",
            "🔄 Smart Food Swaps",
            "🌱 My Companion",
            "🌺 Nourish Garden",
            "🛂 Food Passport",
            "🪙 Student Budget Mode",
            "🧑‍🍳 Fridge Detective",
            "🏃 Lifestyle Tracker",
            "🎲 Mystery Meal",
            "🌟 Flora Plus Premium",
            "⚙️ Profile & Settings"
        ]

        # Handle programmatic navigation target if requested from home
        default_index = 0
        if "nav_target" in st.session_state and st.session_state["nav_target"] in nav_options:
            default_index = nav_options.index(st.session_state["nav_target"])
            del st.session_state["nav_target"]

        selected_page = st.radio(
            "Navigation",
            nav_options,
            index=default_index,
            label_visibility="collapsed"
        )

        st.markdown("---")

        # User Profile info & Logout
        st.caption(f"Signed in as **{st.session_state['display_name']}**")
        tier_label = "👑 Flora Plus VIP" if is_premium else "🌱 Free Explorer"
        st.caption(f"Membership: `{tier_label}`")

        if st.button("🚪 Sign Out", use_container_width=True, type="secondary"):
            logout_user()

    # 5. Route to Selected Feature Page
    if selected_page == "🏡 Home Dashboard":
        render_home_dashboard()
    elif selected_page == "🥗 Food Diary":
        render_food_diary()
    elif selected_page == "📸 Photo Food Vision":
        render_photo_logger()
    elif selected_page == "💭 Mood-to-Meal Engine":
        render_mood_to_meal()
    elif selected_page == "🍜 Discover Restaurants":
        render_restaurant_discovery()
    elif selected_page == "🔄 Smart Food Swaps":
        render_smart_swaps()
    elif selected_page == "🌱 My Companion":
        render_companion_page()
    elif selected_page == "🌺 Nourish Garden":
        render_garden_page()
    elif selected_page == "🛂 Food Passport":
        render_food_passport()
    elif selected_page == "🪙 Student Budget Mode":
        render_budget_mode()
    elif selected_page == "🧑‍🍳 Fridge Detective":
        render_fridge_detective()
    elif selected_page == "🏃 Lifestyle Tracker":
        render_lifestyle_tracker()
    elif selected_page == "🎲 Mystery Meal":
        render_mystery_meal()
    elif selected_page == "🌟 Flora Plus Premium":
        render_premium_page()
    elif selected_page == "⚙️ Profile & Settings":
        render_profile_editor()

if __name__ == "__main__":
    main()
