🏃 Workout Tracker using Nutrition API & Google Sheets
======================================================

A Python automation project that converts natural language workout input (like *"lifted weights 90 min"*) into structured fitness data and logs it directly into a Google Sheet using APIs.

* * * * *

📌 Project Overview
-------------------

This project uses:

-   Natural Language Processing (via Nutrition API)

-   REST APIs

-   Python automation

👉 You simply type your workout in plain English, and the system:

1.  Understands the exercise

2.  Calculates duration & calories burned

3.  Stores it in Google Sheets automatically

* * * * *

🚀 Features
-----------

-   Convert natural language → structured workout data

-   Automatic calorie estimation

-   Google Sheets integration (live tracking)

-   Secure API handling using environment variables

-   Clean and simple Python implementation

* * * * *

🛠️ Tech Stack
--------------

-   Python

-   `requests` library

-   Nutritionix API 

-   Sheety API

-   Google Sheets

* * * * *

📂 Project Structure
--------------------

project/\
│\
├── main.py\
├── config.py        # Stores API keys (not uploaded to GitHub)\
└── README.md

* * * * *

▶️ How It Works
---------------

1.  User enters workout in plain text:

    "lifted weights 90 min"

2.  Nutrition API processes it and returns:

    -   Exercise name

    -   Duration

    -   Calories burned

3.  Data is sent to Google Sheets via Sheety API

* * * * *

📸 Output 
![demo.gif](demo.gif)
* * * * *

⚙️ How to Run
-------------

1.  Clone the repository:\
    `git clone https://github.com/Manglam11/workout_tracking.git`

2.  Install dependencies:\
    `pip install requests dotenv`

3.  Add your API keys in `config.py`

4.  Run the script: \
    `python main.py`

* * * * *

🧠 Key Learnings
----------------

-   Working with REST APIs

-   Handling JSON responses

-   Secure API key management

-   Automating real-world tasks

-   Integrating Python with Google Sheets

* * * * *



🔗 Connect with Me
------------------

If you liked this project or want to collaborate:

👉 [G Mail](mailto:artisticsoul615141@gmail.com) \
👉 [Linked In](https://www.linkedin.com/in/manglam-dubey/)
* * * * *

⭐ Give it a Star!
-----------------

If you found this useful, consider starring ⭐ the repo!