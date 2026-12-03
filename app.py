import json
import sqlite3
import streamlit as st
from streamlit_login_auth_ui.widgets import __login__
from styles import hide_navbar, page_setup, unhide_nav_bar

st.set_page_config(page_title="Sign Language Simulator", page_icon="🤟")

DB_PATH = "simulator.db"


class SimulatorAuth(__login__):
    """Customizes the login screen illustration with local project artwork."""

    def animation(self) -> None:
        st.image("assets/login_hero.png", use_column_width=True)


def init_database():
    with sqlite3.connect(DB_PATH) as conn:
        cursor = conn.cursor()
        cursor.execute(
            """CREATE TABLE IF NOT EXISTS Profile (
                username TEXT PRIMARY KEY,
                name TEXT,
                email_id TEXT
            )"""
        )
        cursor.execute(
            """CREATE TABLE IF NOT EXISTS Alphabet (
                username TEXT,
                letter TEXT,
                PRIMARY KEY (username, letter),
                FOREIGN KEY(username) REFERENCES User(username)
            )"""
        )
        cursor.execute(
            """CREATE TABLE IF NOT EXISTS Words (
                username TEXT,
                word TEXT,
                PRIMARY KEY (username, word),
                FOREIGN KEY(username) REFERENCES User(username)
            )"""
        )
        conn.commit()


def get_username(auth_widget):
    if st.session_state["LOGOUT_BUTTON_HIT"] is False:
        fetched_cookies = auth_widget.cookies
        cookie_key = "__streamlit_login_signup_ui_username__"
        if cookie_key in fetched_cookies:
            return fetched_cookies[cookie_key]
    return None


def _lookup_auth_field(auth_widget, field):
    with open("_secret_auth_.json", "r", encoding="utf-8") as auth_file:
        user_data = json.load(auth_file)
    current_username = get_username(auth_widget)
    for user in user_data:
        if user["username"] == current_username:
            return user.get(field)
    return None


def add_profile_to_database(current_user):
    try:
        with sqlite3.connect(DB_PATH) as conn:
            cursor = conn.cursor()
            cursor.execute(
                """INSERT INTO Profile (username, name, email_id)
                VALUES (?, ?, ?)""",
                (current_user["username"], current_user["name"], current_user["email"]),
            )
    except Exception as exc:
        print(f"Database insert skipped: {exc}")


init_database()

st.markdown(page_setup(), unsafe_allow_html=True)
st.markdown(hide_navbar(), unsafe_allow_html=True)

auth_ui = SimulatorAuth(
    auth_token="courier_auth_token",
    company_name="Sign Language Simulator",
    width=220,
    height=220,
    logout_button_name="Logout",
    hide_menu_bool=True,
    hide_footer_bool=True,
)

if auth_ui.build_login_ui():
    current_user = {
        "username": get_username(auth_ui),
        "name": _lookup_auth_field(auth_ui, "name"),
        "email": _lookup_auth_field(auth_ui, "email"),
        "id": None,
    }
    st.session_state["current_user"] = current_user
    add_profile_to_database(current_user)

    st.markdown(unhide_nav_bar(), unsafe_allow_html=True)

    hero_left, hero_right = st.columns([1.4, 1], gap="medium")
    with hero_left:
        st.markdown("# Sign Language Simulator 🤟")
        st.markdown(
            "Practice American Sign Language (ASL) interactively with real-time "
            "21-point hand landmark tracking and instant ML posture feedback."
        )
    with hero_right:
        st.image("assets/login_hero.png", use_column_width=True)

    st.markdown("---")
    st.markdown(
        """
        <div class="section">
            <h3 class="header">How It Works</h3>
            <p>Your webcam feed is processed with OpenCV and MediaPipe Hands to extract 21 skeletal joint coordinates per frame. Normalized coordinates are classified across pre-trained Scikit-learn models to score your hand sign accuracy live.</p>
        </div>
        <div class="section">
            <h3 class="header">Modules</h3>
            <ul>
                <li><strong>Your Profile:</strong> Track learned alphabets and completed words stored in SQLite.</li>
                <li><strong>Learn Alphabets:</strong> Watch ASL reference videos side-by-side with live webcam feedback.</li>
                <li><strong>Learn Words:</strong> Practice fingerspelling complete words letter by letter.</li>
                <li><strong>Quiz Time:</strong> Test sign recognition with interactive multiple-choice video quizzes.</li>
                <li><strong>Practice Zone:</strong> Challenge yourself with randomized live gesture prompts and scoring.</li>
            </ul>
        </div>
        """,
        unsafe_allow_html=True,
    )
