import streamlit as st
from src.inference import get_prediction

# Initialise session state variable
if 'input_features' not in st.session_state:
    st.session_state['input_features'] = {}

def app_sidebar():
    st.sidebar.header('Botanist')

    sepallength,sepalwidth,petallength,petalwidth

    sepallength = st.sidebar.text_input("Sepal Length")
    sepalwidth = st.sidebar.text_input("Sepal Width")
    petallength = st.sidebar.text_input("Petal Length")
    petalwidth = st.sidebar.text_input("Petal Width")

    #dep = st.sidebar.text_input("No. of Dependents")
    #ln_amt = st.sidebar.text_input("Loan Amount '000s", placeholder="in '000s")
    #ln_tm = st.sidebar.text_input("Loan Term")
    #cbl = st.sidebar.text_input("CIBIL Score (300-900)")
    #rav = st.sidebar.text_input("Residential Assets Value '000s", placeholder="in '000s")

    def get_input_features():
        input_features = {'sepallength': float(sepallength),
                          'sepalwidth': float(sepalwidth),
                          'petallength': float(petallength),
                          'petalwidth': float(petalwidth)
                         }
        return input_features
    sdb_col1, sdb_col2 = st.sidebar.columns(2)
    with sdb_col1:
        predict_button = st.sidebar.button("Assess", key="predict")
    with sdb_col2:
        reset_button = st.sidebar.button("Reset", key="clear")
    if predict_button:
        st.session_state['input_features'] = get_input_features()
    if reset_button:
        st.session_state['input_features'] = {}
    return None

def app_body():
    title = '<p style="font-family:arial, sans-serif; color:Black; font-size: 40px;"><b> Figure out the type of your iris!</b></p>'
    st.markdown(title, unsafe_allow_html=True)
    default_msg = '**System assessment says:** {}'
    if st.session_state['input_features']:
        assessment = get_prediction(sepallength=st.session_state['input_features']['sepallength'],
                                    sepalwidth=st.session_state['input_features']['sepalwidth'],
                                    petallength=st.session_state['input_features']['petallength'],
                                    petalwidth=st.session_state['input_features']['petalwidth'])
        
        #if assessment == 'Setosa':
        #    st.success(default_msg.format('Approved'))
        #elif assessment == '':
        #    st.success(default_msg.format('Approved'))
        #else:
        #    st.warning(default_msg.format('Rejected'))

        st.success(default_msg.format(assessment))

    return None

def main():
    app_sidebar()
    app_body()
    return None

if __name__ == "__main__":
    main()