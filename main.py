from fastapi import FastAPI
import joblib
import uvicorn
from pydantic import BaseModel

telco_app = FastAPI()

model = joblib.load('log_model.pkl')
scaler = joblib.load('log_scaler.pkl')

new_gender = ['male', 'female']
new_multi = ['No', 'Yes']
new_internet = ['Fiber', 'No']
new_onlinesecurity = ['No', 'Yes']
new_onlinebackup = ['Yes', 'No']
new_deviceprotection = ['Yes', 'No']
new_techsupport = ['Yes', 'No']
new_streamingTV = ['Yes', 'No']
new_streamingMovie = ['Yes', 'No']
new_contract = ['One', 'Two']
new_paymentMethod = [
    'Electronic check',
    'Mailed check'
]

class TelcoSchema(BaseModel):
    tenure: int
    MonthlyCharges: float
    TotalCharges: int
    Gender: str
    SeniorCitizen_1: int
    Partner: int
    Dependents: int
    PhoneService: int
    MultipleLines : str
    InternetService : str
    OnlineSecurity: str
    OnlineBackup: str
    DeviceProtection: str
    TechSupport: str
    StreamingTV: str
    StreamingMovies: str
    Contract: str
    PaperlessBilling_Yes: int
    PaymentMethod: str

@telco_app.post('/predict/')
async def predict(telco: TelcoSchema):
    telco_dict = telco.dict()

    gender = telco_dict.pop('Gender')

    gender1_0 = [
        1 if gender == i else 0 for i in new_gender
    ]

    multi = telco_dict.pop('MultipleLines')

    multi1_0 = [
        1 if multi == i else 0 for i in new_multi
    ]

    internet = telco_dict.pop('InternetService')

    internet1_0 = [
        1 if internet == i else 0 for i in new_internet
    ]

    onlinesecurity = telco_dict.pop('OnlineSecurity')

    onlinesecurity1_0 = [
        1 if onlinesecurity == i else 0 for i in new_onlinesecurity
    ]

    onlinebackup = telco_dict.pop('OnlineBackup')

    onlinebackup1_0 = [
        1 if onlinebackup == i else 0 for i in new_onlinebackup
    ]

    deviceprotection = telco_dict.pop('DeviceProtection')

    deviceprotection1_0 = [
        1 if deviceprotection == i else 0 for i in new_deviceprotection
    ]

    techsupport = telco_dict.pop('TechSupport')

    techsupport1_0 = [
        1 if techsupport == i else 0 for i in new_techsupport
    ]

    streamingTV = telco_dict.pop('StreamingTV')

    streamingTV1_0 = [
        1 if streamingTV == i else 0 for i in new_streamingTV
    ]

    streamingMovie = telco_dict.pop('StreamingMovies')

    streamingMovie1_0 = [
        1 if streamingMovie == i else 0 for i in new_streamingMovie
    ]

    contract = telco_dict.pop('Contract')

    contract1_0 = [
        1 if contract == i else 0 for i in new_contract
    ]

    paymentMethod = telco_dict.pop('PaymentMethod')

    paymentMethod1_0 = [
        1 if paymentMethod == i else 0 for i in new_paymentMethod
    ]

    features = (list(telco_dict.values()) + gender1_0 + multi1_0 + internet1_0 + onlinesecurity1_0 +
                onlinebackup1_0 + deviceprotection1_0 + techsupport1_0 + streamingTV1_0 + streamingMovie1_0 + contract1_0 + paymentMethod1_0)

    scaled_data = scaler.transform([features])
    pred = model.predict(scaled_data)[0]

    if isinstance(pred, (int, float)):
        final_pred = "Yes" if int(pred) == 1 else "No"
    else:
        final_pred = str(pred)

    return {"answer": final_pred}

if __name__ == '__main__':
    uvicorn.run(telco_app, host='127.0.0.1', port=8000)















