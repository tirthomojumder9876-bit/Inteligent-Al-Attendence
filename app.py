import streamlit as st
from src.screens.home_screen import home_screen
from src.screens.teacher_screen import teacher_screen
from src.screens.student_screen import student_screen

def main(): 
    
    if "login_type" not in st.session_state:
        st.session_state["login_type"] = None   

    if (
        st.session_state["login_type"] is None
        and st.query_params.get("join-code")
        and not st.session_state.get("_join_code_routed")
    ):
        st.session_state["login_type"] = "student"
        st.session_state["_join_code_routed"] = True

    match st.session_state["login_type"]:
        case "teacher":
            teacher_screen()

        case "student":
            student_screen()
            
        case None:
            home_screen()
                

main()