# RetroGamesHub

A full-stack retro game library manager, browser-based emulation launcher, and console-conversion resource built across Harvard's CS50x and CS50P courses.

* **CS50P Video Demo (Python & EmulatorJS Edition):** [Watch on YouTube](https://www.youtube.com/watch?v=MJDnrV9gQZw)
* **CS50x Video Demo (Web & Google Cast Edition):** [Watch on YouTube](https://www.youtube.com/watch?v=-_SCQalRPbQ)
* 
* **Developer:** Eric Jamison (Tennessee, USA)

---

### 🎓 Coursework & Verified Certificates
* **CS50's Introduction to Programming with Python (CS50P)** — *Harvard University (2026)* [Certificate](https://cs50.harvard.edu/certificates/0cb9afc9-e4e6-45fd-8a06-8996e2aef799)
* **CS50's Introduction to Computer Science (CS50x)** — *Harvard University (2026)* [Certificate](https://cs50.harvard.edu/certificates/c0b8b330-08bd-4156-9349-1d9865e0d6bc)

---

### 📖 Project Evolution

#### Phase 2: Python Library & Browser Emulation (CS50P Final Project — Current)
Evolved RetroGamesHub into a dynamic Python web application capable of managing and playing ROMs directly in the browser:
* **Automated ROM Upload & Indexing:** Upload ROM archives (`.zip`, `.nes`, `.sfc`, `.a26`, etc.) via a web form that stores files in `static/roms/` and indexes metadata in SQLite.
* **Library Search & Console Filtering:** Instantly filter collections by system or search by game title.
* **In-Browser Emulation:** Powered by **EmulatorJS** with support for multiple classic consoles and custom core configurations.
* **Controller Support:** Works with keyboard controls or Bluetooth gamepads (tested with a PS4 DualShock 4).
* **Automated Testing:** Includes a `pytest` suite (`test_project.py`) validating core functions, database queries, and routes.

#### Phase 1: Multi-Page Guide & Google Cast Integration (CS50x Final Project — v1.0)
Originally created as a 4-page web hub (`index`, `builds`, `emulators`, and `guide`) focused on converting old laptops into dedicated retro gaming consoles:
* **Interactive Game Recommender:** Dynamically suggests retro titles along with recommended console, emulator, and controller setups.
* **Google Cast Support:** Integrated custom sender functionality (`sender.js`) to cast content to external displays.

---

### 🛠️ Tech Stack
* **Backend & Database:** Python 3, Flask, SQLite
* **Frontend & Emulation:** HTML5, CSS3, JavaScript, Bootstrap, EmulatorJS, Google Cast SDK
* **Testing:** `pytest`

---

### 🚀 Installation & Usage
1. **Clone the repository:**
   ```bash
   git clone [Clone here](https://github.com/frankrhps-sketch/RetroGamesHub)
   cd RetroGamesHub
