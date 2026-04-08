import streamlit as st
#st.title('Home')
about_me=st.Page(
    page='views/about.py',
    title='About Us',
    #icon=':material\home:',
    default=True
)
contact_me=st.Page(
    page='views/contact.py',
    title='Contact Us',
    #icon=':material\home:',
    
)
services_ours=st.Page(
    page='views/service.py',
    title='Our Services',
    #icon=':material\home:',
    
)
pg=st.navigation(pages=[about_me,contact_me, services_ours])
st.logo('image.png')
pg.run()
#st.logo
