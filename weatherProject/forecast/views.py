from django.shortcuts import render

# Create your views here.
from django.http import HttpResponse

##Same function as we have made in the weather_prediction.ipynb except for the weather_view()
#####################################################################################################################################
import requests #Fetch data from API
import pandas as pd #handling and analysing data
import numpy as np # for mathematical operation
from sklearn.model_selection import train_test_split # split data into training and testing part
from sklearn.preprocessing import LabelEncoder # Convert categorial data into numerical values
from sklearn.ensemble import RandomForestClassifier, RandomForestRegressor #models for classification and regression tasks
from sklearn.metrics import mean_squared_error #measure the accuracy of predictions
from datetime import datetime, timedelta #to handle date and time related things
import pytz
import os

API_KEY = "YOUR_API_KEY" #replace your actual api key
BASE_URL = "https://api.openweathermap.org/data/2.5/" #Base url for fetching the datas

def get_current_weather(city):
    url = f"{BASE_URL}weather?q={city}&units=metric&APPID={API_KEY}" #construct the url using variables
    response = requests.get(url) #start fetching the data using get request
    data = response.json() #convert the data into json
    return{
        'city' : data['name'],
        'current_temp' : round(data['main']['temp']),
        'feels_like' : round(data['main']['feels_like']),
        'max_temp' : round(data['main']['temp_max']),
        'min_temp' : round(data['main']['temp_min']),
        'description' : data['weather'][0]['description'],
        'humidity' : round(data['main']['humidity']),
        'country' : data['sys']['country'],
        'wind_gust_dir' : data['wind']['deg'],
        'pressure' : data['main']['pressure'],
        'wind_gust_speed' : data['wind']['speed'],
        'clouds' : data['clouds']['all'],
        'visibility' : data['visibility'],
     }

def read_historical_data(filename):
    df = pd.read_csv(filename) #read the csv file into an dataframe
    df.dropna() #delete missing values rows
    df.drop_duplicates() #remove any duplicates
    return df

def prepare_data(data):
    le = LabelEncoder() #label encoder instance
    data['WindGustDir'] = le.fit_transform(data['WindGustDir'])
    data['RainTomorrow'] = le.fit_transform(data['RainTomorrow'])

    #define feature variables and target variables
    X = data[['MinTemp', 'MaxTemp', 'WindGustDir',
          'WindGustSpeed', 'Humidity', 'Pressure', 'Temp']]    
    y = data['RainTomorrow'] #Target data
    return X, y, le    

def train_rain_model(X, y):
    X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2, random_state=42) #splitting of train and testing part 
    model = RandomForestClassifier(n_estimators=100, random_state=42) # model selection
    model.fit(X_train, y_train) # train the model

    y_predict = model.predict(X_test) #making prediction on the test set

    print(f"Mean Squared Error For Rain Model : {mean_squared_error(y_test, y_predict)}") # print the occured error

    return model

def prepare_regression_data(data, feature):
    X, y = [], [] #empty list for feature and target values respectively

    for i in range(len(data)-1):
        X.append(data[feature].iloc[i])
        y.append(data[feature].iloc[i+1])

    X = np.array(X).reshape(-1, 1)
    y = np.array(y)
    return X, y

def train_regressor_model(X, y):
    Regressor_model = RandomForestRegressor(n_estimators=100, random_state=42)
    Regressor_model.fit(X, y)

    return Regressor_model

def predict_future(Regressor_model, curr_val):
    predictions = [curr_val]

    # Give us the next future predicted data for 5 points or maybe days
    for i in range(5):
        next_val = Regressor_model.predict(np.array([[predictions[-1]]]))
        predictions.append(next_val[0])

    return predictions[1:]

###################################################################################################################################

def weather_view(request):
    if request.method == 'POST':
        city = request.POST.get('city')
        curr_weather = get_current_weather(city) #Get current weather info from the function

        #get the historical data from the csv file
        csv_path = os.path.join('/home/gourav/Weather Projects/Weather-Prediction-II/weather.csv')
        historical_data = read_historical_data(csv_path) 

        #Prepare and train the rain model
        X, y, le = prepare_data(historical_data)
        
        rain_model = train_rain_model(X, y)

        #Map the wind Direction Tuples with the (direction_name, degree range)
        wind_deg = curr_weather['wind_gust_dir'] % 360
        compass_points = [
            ("N", 0, 11.25),
            ("NNE", 11.25, 33.75),
            ("NE", 33.75, 56.25),
            ("ENE", 56.25, 78.75),
            ("E", 78.75, 101.25),
            ("ESE", 101.25, 123.75),
            ("SE", 123.75, 146.25),
            ("SSE", 146.25, 168.75),
            ("S", 168.75, 191.25),
            ("SSW", 191.25, 213.75),
            ("SW", 213.75, 236.25),
            ("WSW", 236.25, 258.75),
            ("W", 258.75, 281.25),
            ("WNW", 281.25, 303.75),
            ("NW", 303.75, 326.25),
            ("NNW", 326.25, 348.75)
        ]
        compass_direction = next(point for point, start, end in compass_points if start <= wind_deg < end)
        compass_direction_encoded = le.transform([compass_direction])[0] if compass_direction in le.classes_ else -1
        
        curr_data = {
            'MinTemp' : curr_weather['min_temp'],
            'MaxTemp' : curr_weather['max_temp'],
            'WindGustDir' : compass_direction_encoded,
            'WindGustSpeed' : curr_weather['wind_gust_speed'],
            'Humidity' : curr_weather['humidity'],
            'Pressure' : curr_weather['pressure'],
            'Temp' :   curr_weather['current_temp'],
        }
        curr_df = pd.DataFrame([curr_data])

        rain_prediction = rain_model.predict(curr_df)[0]

        #Prepare regression model for temperature and humidity
        X_temp, y_temp = prepare_regression_data(historical_data, 'Temp')
        X_hum, y_hum = prepare_regression_data(historical_data, 'Humidity')

        temp_model = train_regressor_model(X_temp, y_temp)
        humid_model = train_regressor_model(X_hum, y_hum)

        #Predict Future Temperature and Humidity
        future_temp = predict_future(temp_model, curr_weather['min_temp'])
        future_hum = predict_future(humid_model, curr_weather['humidity'])

        #Prepare time for future predictions
        timezone = pytz.timezone('Asia/Kolkata')
        now = datetime.now(timezone)
        next_hour = now + timedelta(hours=1)
        next_hour = next_hour.replace(minute=0, second=0, microsecond=0)
        future_time = [(next_hour + timedelta(hours=i)).strftime("%H:00") for i in range(5)]

        #store each future predicted value in different variables
        time1, time2, time3, time4, time5 = future_time
        temp1, temp2, temp3, temp4, temp5 = future_temp
        hum1, hum2, hum3, hum4, hum5 = future_hum

        #Pass the data into a dictionary
        context = {
            'location' : city,
            'Temp' :   curr_weather['current_temp'],
            'MinTemp' : curr_weather['min_temp'],
            'MaxTemp' : curr_weather['max_temp'],
            'feels_like' : curr_weather['feels_like'],
            'Humidity' : curr_weather['humidity'],
            'Clouds' : curr_weather['clouds'],
            'Visibility' : curr_weather['visibility'],
            'description' : curr_weather['description'],
            'city' : curr_weather['city'],
            'country' : curr_weather['country'],

            'time' : datetime.now(),
            'date' : datetime.now().strftime("%B %d, %Y"),

            'wind' : curr_weather['wind_gust_dir'],
            'pressure' : curr_weather['pressure'],
            'visibility' : curr_weather['visibility'],

            'time1' : time1,
            'time2' : time2,
            'time3' : time3,
            'time4' : time4,
            'time5' : time5,

            'temp1' : f"{round(temp1, 1)}°C",
            'temp2' : f"{round(temp2, 1)}°C",
            'temp3' : f"{round(temp3, 1)}°C",
            'temp4' : f"{round(temp4, 1)}°C",
            'temp5' : f"{round(temp5, 1)}°C",

            'hum1' : f"{round(hum1, 1)}%",
            'hum2' : f"{round(hum2, 1)}%",
            'hum3' : f"{round(hum3, 1)}%",
            'hum4' : f"{round(hum4, 1)}%",
            'hum5' : f"{round(hum5, 1)}%"
        }

        return render(request, 'weather.html', context)
    
    return render(request, 'weather.html')
