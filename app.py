import gradio as gr 
import joblib
import pandas as pd

#load the model :

model = joblib.load('model.pkl')
# Define the prediction function
def predict_insurance_cost(age , sex , bmi , children , smoker , region ) :
    input_data = pd.DataFrame({
        "age" : [age] ,
        "sex" : [sex] , 
        "bmi" : [bmi] ,
        "children" : [children] ,
        "smoker" : [smoker] ,
        "region" : [region] 


    })

    prediction = model.predict(input_data)[0]

    return f"The predicted insurance cost is : ${prediction:.2f}"

#gradio interface : 
interface = gr.Interface(
    fn = predict_insurance_cost ,
    inputs= [
        gr.Slider(18 , 100 , step = 1 ,label = "Age"),
        gr.Radio(["male" , "female" ] , label = "Sex"),
        gr.Slider(10.0 , 50.0 ,step = 0.1 , label = "BMI"),
        gr.Slider(0 , 10 , step = 1 , label = "Number of Children"),
        gr.Radio(["yes" , "no"] , label = "Smoker"),
        gr.Dropdown( ["northeast" , "northwest" , "southeast" , "southwest"] , label = "Region")
    ] ,
    outputs = gr.Textbox(label = "Predicted Insurance Cost"),
    title = "predict_insurance_cost"
)
interface.launch(share = True)