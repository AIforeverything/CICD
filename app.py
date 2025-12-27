# fast api application
import pandas as pd
from fastapi import FastAPI
from pydantic import BaseModel
import pickle
# loading the model: 
# for local
# import mlflow

# mlflow.set_tracking_uri("sqlite:///mlflow.db")

# loaded_model = mlflow.sklearn.load_model(
#     "models:/LRModelWithScalingPipeline/1"
# )

#For docker
with open("model.pkl","rb") as m:
    loaded_model=pickle.load(m)
          

#FASTAPI app
app= FastAPI(title='House Price Prediction')

#input schema
class InputData(BaseModel):
    CRIM : float
    ZN : float
    INDUS: float
    CHAS :float 
    NOX: float
    RM: float
    AGE:float
    DIS: float
    RAD: float
    TAX: float
    PTRATIO: float
    B: float
    LSTAT: float

# prediction end point
@app.post("/predict")
def predict(data: InputData):
    #loading data into a dataframe
    df=pd.DataFrame([{
        'CRIM': data.CRIM,	
        'ZN':data.ZN,	
        'INDUS':data.INDUS,	
        'CHAS':data.CHAS,	
        'NOX':data.NOX,
        'RM':data.RM,
        'AGE':data.AGE,	
        'DIS':data.DIS,	
        'RAD':data.RAD,	
        'TAX':data.TAX	,
        'PTRATIO':data.PTRATIO,
        'B':data.B,	
        'LSTAT':data.LSTAT
    }])

    #prediction
    prediction=loaded_model.predict(df)

    return {
        'prediction': float(prediction[0])
    }


