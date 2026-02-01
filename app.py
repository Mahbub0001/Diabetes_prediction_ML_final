import gradio as gr
import pickle
import pandas as pd
import numpy as np


with open('diabetes_model.pkl', 'rb') as file:
        model = pickle.load(file)

def predict_diabetes(Pregnancies, Glucose, BloodPressure, SkinThickness, Insulin, BMI, DiabetesPedigreeFunction, Age):

    input_data = pd.DataFrame([{
        'Pregnancies': Pregnancies,
        'Glucose': Glucose,
        'BloodPressure': BloodPressure,
        'SkinThickness': SkinThickness,
        'Insulin': Insulin,
        'BMI': BMI,
        'DiabetesPedigreeFunction': DiabetesPedigreeFunction,
        'Age': Age
    }])

    input_data = input_data.astype(float)
    prediction = model.predict(input_data)

    return "Diabetic" if int(prediction[0]) == 1 else "Not Diabetic"



interface = gr.Interface(
    fn=predict_diabetes,
    inputs=[
        gr.Number(label="Pregnancies"),
        gr.Number(label="Glucose"),
        gr.Number(label="BloodPressure"),
        gr.Number(label="SkinThickness"),
        gr.Number(label="Insulin"),
        gr.Number(label="BMI"),
        gr.Number(label="DiabetesPedigreeFunction"),
        gr.Number(label="Age"),
        
    ],
    outputs=gr.Textbox(label="Prediction"),
    title="Diabetes Prediction",
    description="Enter the health parameters to predict if a person is diabetic or not."
)


interface.launch(share=True)
