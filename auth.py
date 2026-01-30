import streamlit as st
import streamlit_authenticator as stauth

def require_login():
    # ================= AUTH CONFIG =================
    credentials = {
        "usernames": {
            st.secrets["auth"]["username"]: {
                "name": st.secrets["auth"]["name"],
                "password": st.secrets["auth"]["password"]
            }
        }
    }

    cookie = st.secrets["cookie"]

    authenticator = stauth.Authenticate(
        credentials,
        cookie["name"],
        cookie["key"],
        cookie["expiry_days"]
    )
    # ================= LOGIN UI =================
    authenticator.login(location="main")
    auth_status = st.session_state.get("authentication_status")
    st.markdown("""
        <style>
        div[data-testid="stForm"] {
            max-width: 380px;
            margin:0 auto;
            padding: 28px;
            border-radius: 16px;
            background: #ffffff;
            box-shadow: 0 12px 30px rgba(0,0,0,0.08);
        }
        /* === JUDUL LOGIN TENGAH === */
        div[data-testid="stForm"] h2 {
            text-align: center;
            font-size: 22px;
            font-weight: 700;
            margin-bottom: 18px;
        }
        div[data-testid="stForm"] h2 {
            text-align: center;
            font-size: 22px;
            font-weight: 700;
        }
        div[data-testid="stForm"] input {
            border-radius:10px;
        }
        div[data-testid="stTextInput"] button {
            display: none !important;
        }
        div[data-testid="stForm"] button {
            width: 100%;
            border-radius: 10px;
            background: #111827;
            color: white;
        }
        </style>
        """, unsafe_allow_html=True)
    
    if auth_status is None:
        st.stop()

    if auth_status is False:
        st.markdown("""
        <div style="
            max-width:380px;
            margin: 12px auto 0 auto;
            padding:12px 14px;
            border-radius:12px;
            background:#fee2e2;
            color:#991b1b;
            font-size:14px;
            font-weight:500;
            border:1px solid #fecaca;
            text-align:center;
        ">
            Username atau password salah
        </div>
        """, unsafe_allow_html=True)

        st.stop()

    return authenticator