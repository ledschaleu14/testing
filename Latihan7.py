import streamlit as st
st.title('Perkenalkan Dirimu')
step = st.button('Mau?')

if "step" not in st.session_state:
    st.session_state.step = 1

if st.session_state.step == 1:
    st.text_input('Halo, siapa namamu? ')
    kirim = st.button('Kirim')
    if kirim:
         st.session_state.kirim = kirim
         st.session_state.step = 2
         st.rerun()


elif st.session_state.step == 2:
        st.text_input('Salam kenal, namaku Kun Zidane. Kamu orang mana? ')
        kirims = st.button('Kirim')
        if kirims:
            st.session_state.kirims = kirims
            st.session_state.step = 3
            st.rerun()

elif st.session_state.step == 3:
      st.text_input('Aku dari Purworejo, lahir dan tinggal di sini juga. Bagaimana harimu? ')
      kirimk = st.button('Kirim')
      if kirimk:
           st.session_state_kirimk = kirimk
           st.session_state.step = 4
           st.rerun()

elif st.session_state.step == 4:
     st.write('Semoga kita bisa berteman >_<')
           
