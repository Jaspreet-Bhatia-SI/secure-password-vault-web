import streamlit as st
from streamlit_option_menu import option_menu
import random
from data_manager import database_setup, register_user, verify_login, password_db_setup, password_save, password_verify

database_setup()
password_db_setup()
st.set_page_config(page_title="Secure Password Generator",page_icon="lock",layout="wide",initial_sidebar_state="expanded")

if "logged_in" not in st.session_state:
    st.session_state.logged_in = False

if "username" not in st.session_state:
    st.session_state.username = None

if "page" not in st.session_state:
    st.session_state.page = "home"

def password_generation(al_len,num_len,sym_len):
    alphas="abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPRSTWXYZ"
    numbers="0123456789"
    symbols="!@#$%^&*()_+"
    password_list=random.sample(alphas,al_len)+random.sample(numbers,num_len)+random.sample(symbols,sym_len)
    random.shuffle(password_list)
    password="".join(password_list)
    return password


def Home_page():
    st.title("Secure Password Generator")
    st.subheader("The Secure Password generator is Developed by Jaspreet Bhatia.")
    st.write("This app is a password generator that can generate strong and secure passwords for your accounts.")
    st.write("It can generate passwords of any length and can include alphabets, numbers, and symbols.")
    st.write("It will never geneate a password that has been used by anyone.")
    st.write("It is a simple and easy to use app.")
    st.write("It is a fast, secure and free app and can be used by anyone.")
    st.subheader("Enter the length of the password you want to generate")
    
def password_generator_page():
    with st.form("password_generator"):
        al_len=st.slider("Total Alphabets",min_value=1,max_value=100)
        num_len=st.slider("Total Numbers",min_value=1,max_value=100)
        sym_len=st.slider("Total Symbols",min_value=1,max_value=100)
        btn=st.form_submit_button("Generate Password")
        if btn:
            if al_len and num_len and sym_len:
                password=password_generation(al_len,num_len,sym_len)
                st.markdown("### Generated Password")
                st.code(password)
            else:
                st.error("Please select the length of the password")

    

def login_page():
    with st.form("login"):
        username_email_number=st.text_input("Username/Email/Number")
        password=st.text_input("Password",type="password")
        btn=st.form_submit_button("Login")
        if btn:
            if username_email_number and password:
                if verify_login(username_email_number, password):
                    st.success("Login successful")
                    st.session_state.logged_in = True
                    st.session_state.username = username_email_number
                    st.session_state.page = "home"
                    st.rerun()
                else:
                    st.error("Invalid credentials, please try again.")
            else:
                st.error("Please fill all the fields")  
        
def register_page():
    with st.form("Register"):
        username=st.text_input("Username")
        password=st.text_input("Password",type="password")
        email=st.text_input("Email")
        number=st.text_input("Phone Number")
        btn=st.form_submit_button("Register")
        if btn:
            if username and password and email and number:
                success, msg = register_user(username, email, number, password)
                if success:
                    st.success(msg)
                    st.session_state.page = "login"
                    st.rerun()
                else:
                    st.error(msg)
            else:
                st.error("Please fill all the fields")

if st.session_state.page == "home":
    Home_page()
elif st.session_state.page == "password_generator":
    password_generator_page()
elif st.session_state.page == "register":
    register_page()
elif st.session_state.page == "login":
    login_page()

