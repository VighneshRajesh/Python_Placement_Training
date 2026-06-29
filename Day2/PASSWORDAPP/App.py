# password="1Vighnesh@"
# flag=0
# if(len(password)>=8):
#     for i in password:
#         if (i in "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz123456789~`!@#$%^&*_-+=<>?"):
#             flag+=1
#     if(flag==len(password)):
#         print("valid")
# else:
#     print("invalid")
import streamlit as st
st.title("Password Analyser")
password=st.text_input("Enter the password",type="password")
if st.button("validate"):
    upper=lower=digits=special=False
    for ch in password:
        if ch.isupper():
            upper=True
        elif ch.islower():
            lower=True
        elif ch.isdigit():
            digits=True
        else:
            special=True
        
if len(password)>=8 and upper and lower and digits and special:
    st.success("strong password,ThankYou")
else:
    st.error("Invalid Password")
    if len(password)<=8:
        st.warning("password hould be atleast 8 characters")
    if not upper:
        st.warning("password should contain atleast one uppercase letter") 
    if not lower:
        st.warning("password should contain atleast one lowercase letter") 
    if not digits:
        st.warning("password should contain atleast one digit") 
    if not special:
        st.warning("password should contain atleast one special character") 