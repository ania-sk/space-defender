# 🚀 Space Defender

## 🌌 About the project

**Space Defender** is a Flask web application that allows users to explore Near Earth Objects (NEOs) detected by NASA.

The application uses NASA **Near Earth Object Web Service (NeoWs) API** to display information about asteroids approaching Earth, including their distance, velocity, estimated size and potential hazard status.

The project was created to practice Python backend development, external API integration and building a complete data-driven web application.

---

# 📸 Screenshots

| Home page                                         | Date selection                                         |
| ------------------------------------------------- | ------------------------------------------------------ |
| ![Home page](static/images/screenshots/home.webp) | ![Date selection](static/images/screenshots/date.webp) |

| Asteroid overview                                              | Statistics                                               |
| -------------------------------------------------------------- | -------------------------------------------------------- |
| ![Asteroid overview](static/images/screenshots/asteroids.webp) | ![Statistics](static/images/screenshots/statistics.webp) |

| Sorting                                            | Error handling                                          |
| -------------------------------------------------- | ------------------------------------------------------- |
| ![Sorting](static/images/screenshots/sorting.webp) | ![Error handling](static/images/screenshots/error.webp) |

| Mobile view - home                                         | Mobile view - menu                                         |
| ---------------------------------------------------------- | ---------------------------------------------------------- |
| ![Mobile view](static/images/screenshots/mobile-home.webp) | ![Mobile view](static/images/screenshots/mobile-menu.webp) |

---

##

# ✨ Features

## 🌍 NASA API integration

- Fetch asteroid data from NASA NeoWs API
- Search Near Earth Objects by observation date
- Process JSON responses from external API
- Display real-time asteroid information

## ☄️ Asteroid information

The application displays:

- closest asteroid to Earth
- largest asteroid
- fastest asteroid
- distance from Earth
- velocity
- estimated diameter
- potential hazard status

## 📊 Statistics

Users can explore:

- total number of detected asteroids
- number of potentially hazardous objects
- largest asteroid diameter
- highest velocity
- average velocity
- closest distance

## 🔃 Sorting

Asteroids can be sorted by:

- distance
- diameter
- velocity

## ⚠️ Error handling

The application handles external API failures and displays user-friendly messages when NASA data is temporarily unavailable.

---

# 🛠️ Technologies

## Backend

- Python 3
- Flask
- Requests
- python-dotenv

## Frontend

- HTML5
- CSS3
- JavaScript
- Jinja2 templates

## External services

- NASA NeoWs API

## Tools

- Git
- GitHub
- Visual Studio Code

---

# 🎨 Design

The user interface is based on the **Hyperspace** template created by HTML5 UP.

Template:

https://html5up.net/hyperspace

The template was adapted and customized for the needs of this project.

License:

https://html5up.net/license

---

# 🏗️ Project architecture

The application is divided into separate modules:

### `server.py`

Responsible for:

- Flask application setup
- routing
- handling user requests
- rendering templates
- application error handlers

### `nasa_api.py`

Responsible for:

- communication with NASA API
- fetching asteroid data
- processing API responses
- sorting and calculating statistics

### `exceptions.py`

Contains custom application exceptions:

- `NASAApiError`

Used to handle external API failures in a controlled way.

---

# 🔗 NASA API

This project uses:

**NASA Near Earth Object Web Service (NeoWs)**

https://api.nasa.gov/

The API provides information about asteroids approaching Earth.

A NASA API key is required to run the project locally.

---

# ⚙️ Installation

## 1. Clone repository

```bash
git clone https://github.com/ania-sk/space-defender.git
```

Go to project directory:

```bash
cd space-defender
```

---

## 2. Create virtual environment

```bash
python -m venv .venv
```

Activate environment.

### Windows:

```bash
.venv\Scripts\activate
```

---

## 3. Install dependencies

```bash
pip install -r requirements.txt
```

---

## 4. Configure environment variables

Before running the application, create a `.env` file in the project root directory.

Example:

```env
NASA_API_KEY=your_api_key_here
```

You can get your free NASA API key here:

https://api.nasa.gov/

The `.env` file contains sensitive data and should never be committed to the repository.

A template file is included:

```
.env.example
```

Example `.env.example`:

```env
NASA_API_KEY=
```

---

## 5. Run application

Start Flask server:

```bash
python server.py
```

Open in browser:

```
http://127.0.0.1:5000
```

---

# 📂 Project structure

```
space-defender/
│
├── server.py                 # Flask application
├── nasa_api.py               # NASA API communication and data processing
├── exceptions.py             # Custom exceptions
├── requirements.txt
├── .env.example              # Example environment variables
├── .env                      # Local API key (not committed)
│
├── templates/
│
├── static/
│   ├── css/
│   ├── js/
│   ├── images/
│
└── screenshots/

```

# 👩‍💻 Author

Created by **Ania**

Portfolio:

https://anavers.pl

GitHub:

https://github.com/ania-sk
