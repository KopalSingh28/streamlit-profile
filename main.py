import streamlit as st
st.title("Streamlit Lecture")
st.html('<h1>hello</h1>')
pcode='''def func1:
        print("hello")
        return 10'''
#st.pcode(pcode,language="python")
import pandas as pd
import numpy as np
data= pd.DataFrame(np.random.randn(20,3))
chart_data = pd.DataFrame(np.random.randn(30,3),columns=["A","B","C"])
st.line_chart(chart_data)
st.button('Click Me', type='primary')
cal1,cal2,cal3=st.columns(3)
cal1.button('A',type='primary')
cal1.button('B',type='secondary')
cal1.button('C',type='tertiary')