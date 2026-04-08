import streamlit as st

# Title
st.title("Profile Form")

# Sidebar for profile image
st.sidebar.header("Profile")
profile_pic = st.sidebar.file_uploader("Upload Profile Picture", type=["jpg", "png"])

if profile_pic:
    st.sidebar.image(profile_pic, caption="Profile Image", use_column_width=True)

# Main Form
st.header("Personal Details")

name = st.text_input("Name")
email = st.text_input("Email")
phone = st.text_input("Phone")

st.header("Career Info")

career_objective = st.text_area("Career Objective")
education = st.text_area("Education")

st.header("Other Details")

user_id = st.text_input("ID")

# Submit Button
if st.button("Submit"):
    st.success("Form Submitted Successfully!")

    st.write("### Your Data")
    st.write(f"**Name:** {name}")
    st.write(f"**Email:** {email}")
    st.write(f"**Phone:** {phone}")
    st.write(f"**Career Objective:** {career_objective}")
    st.write(f"**Education:** {education}")
    st.write(f"**ID:** {user_id}")