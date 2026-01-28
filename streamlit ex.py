import streamlit as st
st.title("VISHALI'S WEBSITE")
st.write("WELCOME...")

def display_input_row(index):
    left, middle, right = st.columns(3)
    left.text_input('First', key=f'first_{index}')
    middle.text_input('Middle', key=f'middle_{index}')
    right.text_input('Last', key=f'last_{index}')

if 'rows' not in st.session_state:
    st.session_state['rows'] = 0

def increase_rows():
    st.session_state['rows'] += 1

st.button('Add person', on_click=increase_rows)

for i in range(st.session_state['rows']):
    display_input_row(i)

# Show the results
st.subheader('People')
for i in range(st.session_state['rows']):
    st.write(
        f'Person {i+1}:',
        st.session_state[f'first_{i}'],
        st.session_state[f'middle_{i}'],
        st.session_state[f'last_{i}']
    )

import pandas as pd
import time

def expensive_process(option, add):
    with st.spinner('Processing...'):
        time.sleep(5)
    df = pd.DataFrame({'A': [1, 2, 3], 'B': [4, 5, 6], 'C':[7, 8, 9]}) + add
    return (df, add)

cols = st.columns(2)
option = cols[0].selectbox('Select a number', options=['1', '2', '3'])
add = cols[1].number_input('Add a number', min_value=0, max_value=10)

if 'processed' not in st.session_state:
    st.session_state.processed = {}

if st.button('Process'):
    result = expensive_process(option, add)
    st.session_state.processed[option] = result
    st.write(f'Option {option} processed with add {add}')
    result[0]

if st.button('Button 1'):
    st.write('Button 1 was clicked')
    if st.button('Button 2'):
        
        st.write('Button 2 was clicked')

if st.button('Sign up'):
    name = st.text_input('Name')

    if name:
        st.success(f'Welcome {name}')

file = st.file_uploader("Upload a file", type="csv")

if st.button('Get data'):
    df = pd.read_csv(file)
    st.write(df)

if st.button('Save'):
    df.to_csv('data.csv')

main_page = st.Page("main_page.py", title="Main page", icon="🎈")
page_2 = st.Page("page_2.py", title="page 2", icon="❄️")
page_3 = st.Page("page_3.py", title="page 3", icon="🎉")


pg = st.navigation([main_page, page_2, page_3])

pg.run()   

st.markdown("# Main page🎈")
st.sidebar.markdown("# Main page 🎈")

st.markdown("# Page 2 ❄️")
st.sidebar.markdown("# Page 2 ❄️")

st.markdown("# Page 3 🎉")
st.sidebar.markdown("# Page 3 🎉")

showErrorDetails = "none"

primaryColor = "#F63398"
backgroundColor = "pink"