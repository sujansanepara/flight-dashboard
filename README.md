# ✈️ Flight Analytics Dashboard

A **Streamlit-based web application** that allows users to explore flight data, search routes, and visualize insights using interactive charts.

---

## 🚀 Features

* 🔍 **Search Flights**

  - Search flights between source and destination cities
  - View available flights like:
    - Airline
    - Route
    - Departure Time
    - Duration
    - Price

* 📊 **Analytics Dashboard**

  * Airline distribution (Pie Chart)
  * Busy airports (Bar Chart)
  * Daily flight trends (Line Chart)

---

## 🛠️ Tech Stack

* **Frontend:** Streamlit  
* **Backend:** Python  
* **Database:** MySQL  
* **Libraries:**

  * pandas  
  * plotly  
  * mysql-connector-python  
  * python-dotenv  

---

## 📁 Project Structure

```
flight-dashboard/
│
├── app.py              # Main Streamlit app
├── db.py               # Database connection & queries
├── .env                # Environment variables (not pushed)
├── .gitignore
├── requirements.txt
└── README.md
```

---

## ⚙️ Setup Instructions

### 1️⃣ Clone the repository

```
git clone https://github.com/your-username/flight-dashboard.git
cd flight-dashboard
```

---

### 2️⃣ Install dependencies

```
pip install -r requirements.txt
```

---

### 3️⃣ Configure environment variables

Create a `.env` file in the root directory:

```
DB_HOST=your_host
DB_USER=your_user
DB_PASSWORD=your_password
DB_NAME=your_database
```

---

### 4️⃣ Run the application

```
streamlit run app.py
```

---

## 🗄️ Database Setup

* Create a MySQL database named **`flights`**
* Ensure it contains a table named **`flights`** with fields like:

```
Airline
Source
Destination
Route
Dep_Time
Duration
Price
Date_of_Journey
```


---

## 🔒 Security Notes

* `.env` file is excluded using `.gitignore`
* Database credentials are not exposed publicly



---

## 🤝 Contributing

Feel free to fork this repo and submit pull requests.


---

## 👨‍💻 Author

GitHub: https://github.com/sujansanepara
