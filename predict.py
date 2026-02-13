import pickle
import pandas as pd 

pipe = pickle.load(open('car_price_model.pkl','rb'))

def predict_car_price():
    name = input("Enter car name: ")
    company = input("Enter company: ")
    year = int(input("Enter year: "))
    kms_driven = int(input("Enter kms driven: "))
    fuel_type = input("Enter fuel type: ")

    input_df = pd.DataFrame(
        [[name, company, year, kms_driven, fuel_type]],
        columns=['name', 'company', 'year', 'kms_driven', 'fuel_type']
    )

    price = pipe.predict(input_df)
    print("Estimated Price ₹", int(price[0]))

predict_car_price()
