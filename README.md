# 🐍 Python Learning Journey

A structured record of my progress from Python fundamentals to object-oriented programming, APIs, automation, and desktop GUI applications.

**Author:** Abubaker Baobaid  
**Field:** Computer Science / Artificial Intelligence  
**University:** Effat University

## What I learned

- Variables, input/output, type conversion, operators, and formatted strings
- Conditionals, loops, validation, lists, tuples, sets, and dictionaries
- Functions, parameters, return values, `*args`, `**kwargs`, and comprehensions
- Error handling, files, modules, dates, timers, and threading
- Classes, inheritance, multiple inheritance, `super()`, polymorphism, abstract classes, properties, and magic methods
- REST API requests with `requests`
- Desktop interfaces using PyQt5
- Basic computer vision experimentation with OpenCV and YOLO

## Repository structure

```text
01_learning_notes/       Preserved day-by-day study notes
02_console_projects/     Terminal projects and games
03_oop_examples/         Classes, inheritance, and abstraction
04_gui_projects/         PyQt5 desktop applications
05_api_and_automation/   APIs, alarms, and computer vision experiments
assets/                  Non-sensitive project assets
```

## Featured projects

| Project | Main concepts |
|---|---|
| Banking App | Functions, validation, loops |
| Hangman | Collections, loops, game state |
| Substitution Cipher | String processing and mappings |
| Digital Clock | PyQt5, QTimer, QTime |
| Stopwatch | Signals, slots, layouts, timers |
| Weather App | PyQt5, REST API, error handling |
| YOLO Person Tracking | OpenCV, Ultralytics YOLO |

> The slot-machine example uses virtual points only and is included strictly as a programming exercise.

## Setup

```bash
python3 -m venv .venv
source .venv/bin/activate       # macOS/Linux
pip install -r requirements.txt
```

For the weather app, create your own API key and set it locally:

```bash
export OPENWEATHER_API_KEY="your_key_here"
python 04_gui_projects/weather_app.py
```

Do not commit `.env` files or API keys.

## Run examples

```bash
python 02_console_projects/hangman.py
python 03_oop_examples/car_demo.py
python 04_gui_projects/digital_clock.py
```

## Computer vision note

`person_tracking_yolo.py` downloads/uses model weights locally. Model files such as `*.pt` are intentionally excluded from Git because they are generated dependencies and can be large.

## Status

✅ Completed introductory Python course  
➡️ Next: Git/GitHub, SQL, Docker, cloud fundamentals, and AI projects

## License

MIT License — see [LICENSE](LICENSE).

## Repository overview

Python learning exercises and practical projects.

**Topics:** `python` · `learning` · `programming` · `desktop-app`

## Project visual

![Illustrative project preview](https://raw.githubusercontent.com/Artificial-Intelligence-CS3081/AI/main/CS3081/Portfolio/assets/project-images/python.png)

*Portfolio illustration, not a verified screenshot of the running application.*

