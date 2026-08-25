import streamlit as st
import requests
import os

# =====================================================
# Backend URL
# =====================================================

BACKEND_URL = "http://127.0.0.1:8000"

# =====================================================
# Streamlit Configuration
# =====================================================

st.set_page_config(
    page_title="AI Meeting Intelligence Platform",
    page_icon="🎤",
    layout="wide"
)

# =====================================================
# Session State
# =====================================================

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "user_name" not in st.session_state:
    st.session_state.user_name = ""

# =====================================================
# LOGIN / SIGNUP PAGE
# =====================================================

if not st.session_state.logged_in:

    st.title("🎤 AI Meeting Intelligence Platform")

    login_tab, signup_tab = st.tabs(["🔑 Login", "📝 Sign Up"])

    # ---------------- LOGIN ---------------- #

    with login_tab:

        st.subheader("Login")

        login_email = st.text_input(
            "Email",
            key="login_email"
        )

        login_password = st.text_input(
            "Password",
            type="password",
            key="login_password"
        )

        if st.button("Login", use_container_width=True):

            response = requests.post(
                f"{BACKEND_URL}/login",
                json={
                    "email": login_email,
                    "password": login_password
                }
            )

            data = response.json()

            if data["success"]:

                st.session_state.logged_in = True
                st.session_state.user_name = data["name"]

                st.success("Login Successful!")
                st.rerun()

            else:
                st.error(data["message"])

    # ---------------- SIGNUP ---------------- #

    with signup_tab:

        st.subheader("Create Account")

        signup_name = st.text_input("Full Name")

        signup_email = st.text_input(
            "Email",
            key="signup_email"
        )

        signup_password = st.text_input(
            "Password",
            type="password",
            key="signup_password"
        )

        if st.button("Create Account", use_container_width=True):

            response = requests.post(
                f"{BACKEND_URL}/signup",
                json={
                    "name": signup_name,
                    "email": signup_email,
                    "password": signup_password
                }
            )

            data = response.json()

            if data["success"]:
                st.success("Account created successfully! Please login.")
            else:
                st.error(data["message"])

# =====================================================
# DASHBOARD
# =====================================================

else:

    # ---------------- Sidebar ---------------- #

    st.sidebar.title("📂 Meeting History")

    try:
        response = requests.get(f"{BACKEND_URL}/meetings")

        if response.status_code == 200:

            meetings = response.json()["meetings"]

            if meetings:

                for meeting in meetings:

                    st.sidebar.markdown(
                        f"### 📌 {meeting['meeting_title']}"
                    )

                    st.sidebar.caption(meeting["created_at"])
                    st.sidebar.divider()

            else:
                st.sidebar.info("No meetings found.")

    except:
        st.sidebar.error("Backend not available.")

    # ---------------- Header ---------------- #

    col1, col2 = st.columns([5, 1])

    with col1:
        st.title("🎤 AI Meeting Intelligence Platform")
        st.success(f"Welcome, {st.session_state.user_name} 👋")

    with col2:

        if st.button("Logout"):

            st.session_state.logged_in = False
            st.session_state.user_name = ""

            st.rerun()

    st.divider()

    # =====================================================
    # SEARCH MEETINGS
    # =====================================================

    st.subheader("🔍 Search Meetings")

    keyword = st.text_input(
        "Search by keyword",
        placeholder="client, sprint, payment..."
    )

    if st.button("Search", use_container_width=True):

        response = requests.get(
            f"{BACKEND_URL}/search-meetings",
            params={"keyword": keyword}
        )

        if response.status_code == 200:

            data = response.json()

            st.success(
                f"Found {data['results_found']} meeting(s)"
            )

            if data["results_found"] == 0:
                st.warning("No meetings found.")

            for meeting in data["meetings"]:

                with st.expander(
                    f"📌 {meeting['meeting_title']}"
                ):

                    st.write("### 📝 Summary")
                    st.write(meeting["summary"])

                    st.write("### 👤 Speaker")
                    st.write(meeting["speaker"])

                    st.write("### 💬 Discussion Topics")

                    for topic in meeting["discussion_topics"]:
                        st.write(f"• {topic}")

                    st.write("### 📄 Transcript")
                    st.write(meeting["transcript"])

    st.divider()

    # =====================================================
    # UPLOAD AUDIO
    # =====================================================

    st.subheader("🎙 Upload Meeting Audio")

    uploaded_file = st.file_uploader(
        "Upload MP3 / WAV / M4A",
        type=["mp3", "wav", "m4a"]
    )

    if uploaded_file is not None:

        st.success(f"Uploaded: {uploaded_file.name}")

        if st.button(
            "Generate Meeting Insights",
            use_container_width=True
        ):

            with st.spinner(
                "Analyzing meeting with Whisper + Gemini..."
            ):

                files = {
                    "audio": (
                        uploaded_file.name,
                        uploaded_file,
                        uploaded_file.type
                    )
                }

                response = requests.post(
                    f"{BACKEND_URL}/upload-audio",
                    files=files
                )

                if response.status_code == 200:

                    data = response.json()

                    st.success("Meeting processed successfully!")

                    st.divider()

                    # ---------------- Summary ---------------- #

                    st.subheader("📝 AI Summary")
                    st.write(data["summary"])

                    # ---------------- AI Voice Summary ---------------- #

                    st.subheader("🔊 Listen to AI Summary")

                    try:

                        audio_path = data["summary_audio"]

                        with open(
                            f"../backend/{audio_path}",
                            "rb"
                        ) as audio_file:

                            audio_bytes = audio_file.read()

                        st.audio(
                            audio_bytes,
                            format="audio/mp3"
                        )

                    except Exception:
                        st.warning(
                            "Audio summary could not be loaded."
                        )

                    # ---------------- Language ---------------- #

                    st.subheader("🌐 Language")
                    st.info(data["language"])

                    # ---------------- Key Decisions ---------------- #

                    st.subheader("📌 Key Decisions")

                    if data["key_decisions"]:

                        for decision in data["key_decisions"]:
                            st.write(f"• {decision}")

                    else:
                        st.write("No key decisions detected.")

                    # ---------------- Action Items ---------------- #

                    st.subheader("✅ Action Items")

                    if data["action_items"]:

                        for action in data["action_items"]:

                            st.markdown(
                                f"""
                                **Task:** {action['task']}

                                **Owner:** {action['owner']}
                                """
                            )

                            st.divider()

                    else:
                        st.write("No action items detected.")

                    # ---------------- Discussion Topics ---------------- #

                    st.subheader("💬 Discussion Topics")

                    if data["discussion_topics"]:

                        for topic in data["discussion_topics"]:
                            st.write(f"• {topic}")

                    else:
                        st.write("No discussion topics detected.")

                    # ---------------- Transcript ---------------- #

                    with st.expander("📄 View Full Transcript"):

                        st.write(data["transcript"])

                else:
                    st.error("Failed to process meeting.")