# 🌤️ ML Weather Prediction & Real-Time Dashboard

A full-stack, data-driven web application that forecasts meteorological trends using Machine Learning while seamlessly integrating live weather data. Built with **Django**, this project combines historical predictive modeling with real-time API fetching to deliver interactive weather insights through a beautifully designed frontend.

## 🔗 Repository
[https://github.com/GOURAV-SAHA007/Weather-Prediction](https://github.com/GOURAV-SAHA007/Weather-Prediction)

---

## ⚙️ Tech Stack & Architecture

* **Backend Framework:** Django (Python)
* **Machine Learning & EDA:** Jupyter Notebook, Scikit-Learn, Pandas, NumPy
* **Frontend:** HTML5, CSS3, JavaScript
* **Data Visualization:** JavaScript (for dynamic graph rendering)
* **Live Data Integration:** OpenWeather API
* **Training Data:** Custom `weather.csv` dataset

---

## 🚀 Key Features

* **Exploratory Data Analysis (EDA):** Extensive data preprocessing, visualization, and model experimentation conducted in Jupyter Notebooks prior to deployment.
* **Predictive ML Modeling:** Trained on a comprehensive `weather.csv` dataset to forecast future climate metrics based on historical patterns.
* **Real-Time API Integration:** Fetches live, up-to-the-minute weather data via the OpenWeather API to cross-reference with model predictions.
* **Interactive Data Visualization:** Utilizes JavaScript to render clean, dynamic graphs directly on the web interface, making complex data easy to read.
* **Beautiful UI:** A responsive, modern frontend powered by Django's templating engine, customized with HTML, CSS, and JS.

---

## 🛠️ Installation & Local Setup

To run this Django project locally on your machine, follow these steps:

1. **Clone the repository:**
   ```bash
   git clone [https://github.com/GOURAV-SAHA007/Weather-Prediction.git](https://github.com/GOURAV-SAHA007/Weather-Prediction.git)
   cd Weather-Prediction

   ## ⚙️ Installation

### 1. Create a Virtual Environment

```bash
python -m venv env
```

Activate the virtual environment:

**Linux / macOS**

```bash
source env/bin/activate
```

**Windows**

```bash
env\Scripts\activate
```

---

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

---

### 3. Configure the OpenWeather API

1. Create a free account on **OpenWeather** and generate an API key.
2. Add your API key to:

   * `settings.py`, **or**
   * an environment variable (recommended).

---

### 4. Apply Database Migrations

```bash
python manage.py migrate
```

---

### 5. Start the Development Server

```bash
python manage.py runserver
```

Open your browser and visit:

```
http://127.0.0.1:8000
```

to access the Weather Dashboard.

---

# 🧠 Project Workflow

### 📊 Data Analysis & Model Training (Jupyter Notebook)

* Cleaned and preprocessed the `weather.csv` dataset.
* Performed exploratory data analysis and visualizations.
* Trained and evaluated multiple Scikit-Learn models to identify the best-performing predictive model.

⬇️

### ⚙️ Backend (Django)

* Accepts user requests.
* Retrieves live weather data from the OpenWeather API.
* Processes the data using the trained machine learning model.
* Sends prediction results to the frontend.

⬇️

### 🎨 Frontend (HTML • CSS • JavaScript)

* Displays real-time weather information.
* Dynamically generates interactive weather charts.
* Provides a clean and responsive user interface.

---

# 🔮 Future Enhancements

* [ ] Implement automated model retraining using continuously collected weather data.
* [ ] Add interactive **7-day** and **14-day** forecast visualizations powered by advanced time-series models such as **LSTM**.
* [ ] Deploy the application to the cloud using platforms such as **Render**, **Heroku**, or **AWS EC2**.

---

## 👨‍💻 Author

**Developed by Gourav Saha**
