import streamlit as st
import requests

st.title('Telco')

api_url = 'http://127.0.0.1:8000/predict/'

tenure = st.number_input('Tenure')
MonthlyCharges = st.number_input('MonthlyCharges')
TotalCharges = st.number_input('TotalCharges')
Gender = st.selectbox('Gender', ['male', 'feamle'])
SeniorCitizen_1 = st.number_input('SeniorCitizen_1')
Partner = st.number_input('Partner')
Dependents = st.number_input('Dependents')
PhoneService = st.number_input('PhoneService')
MultipleLines = st.selectbox('MultipleLines', ['No', 'Yes'])
InternetService = st.selectbox('InternetService', ['Fiber', 'No'])
OnlineSecurity = st.selectbox('OnlineSecurity', ['No', 'Yes'])
OnlineBackup = st.selectbox('OnlineBackup', ['Yes', 'No'])
DeviceProtection = st.selectbox('DeviceProtection', ['Yes', 'No'])
TechSupport = st.selectbox('TechSupport', ['Yes', 'No'])
StreamingTV = st.selectbox('StreamingTV', ['Yes', 'No'])
StreamingMovies = st.selectbox('StreamingMovies', ['Yes', 'No'])
Contract = st.selectbox('Contract', ['One', 'Two'])
PaperlessBilling_Yes = st.number_input('PaperlessBilling')
PaymentMethod = st.selectbox('PaymentMethod', ['Electronic check','Mailed check'])

teleco_data = {
    'tenure': tenure,
    'MonthlyCharges': MonthlyCharges,
    'TotalCharges': TotalCharges,
    'Gender': Gender,
    'SeniorCitizen_1': SeniorCitizen_1,
    'Partner': Partner,
    'Dependents': Dependents,
    'PhoneService': PhoneService,
    'MultipleLines': MultipleLines,
    'InternetService': InternetService,
    'OnlineSecurity': OnlineSecurity,
    'OnlineBackup': OnlineBackup,
    'DeviceProtection': DeviceProtection,
    'TechSupport': TechSupport,
    'StreamingTV': StreamingTV,
    'StreamingMovies': StreamingMovies,
    'Contract': Contract,
    'PaperlessBilling_Yes': PaperlessBilling_Yes,
    'PaymentMethod': PaymentMethod
}

if st.button('Result'):
    try:
        churn_proba = requests.post(api_url, json=teleco_data, timeout=10)
        if churn_proba.status_code == 200:
            result = churn_proba.json()
            st.json(result)
        else:
            st.error(f'Error: {churn_proba.status_code}')
    except requests.exceptions.RequestException:
        st.error('Не удалось подключиться к Api')