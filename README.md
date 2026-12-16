# Gen-AI

My work for the Gen AI course: notes and examples from class, plus my homework.

## Folders

| Folder | What's in it |
| --- | --- |
| `abhishek/` | **My homework.** One folder per assignment. |
| `python_learning/` | Python basics from class: hello, maths, errors, the four pillars of OOP |
| `oops/` | Classes and objects (`student.py`) |
| `moduleLeaningg/` | Importing your own modules |
| `file_handling/` | Reading and writing files, and JSON |
| `api/` | Calling a web API with `requests` |
| `shivansh/` | Shivansh's homework |

## Homework

| # | Homework | Folder | What it does |
| --- | --- | --- | --- |
| 1 | Chatbot | `abhishek/chatbot/` | A rule-based chatbot that replies to greetings and questions about Python and GenAI. It picks the closest reply using `difflib`. |
| 2 | File operations | `abhishek/file_handling/` | Write, read and append to `prompt.txt`, and the `r+` and `w+` modes |

Add a row each time you finish a new homework.

## Setup

Uses Python 3.12 and a virtual environment in `.venv` (it is not uploaded to GitHub).

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install requests
```

Use `python -m pip` rather than `pip`: Windows can block the `pip.exe` inside `.venv`.

## Running a homework

Go into the homework's folder first. The file examples open `prompt.txt` from the folder you run them in.

```powershell
cd abhishek\chatbot
python main.py
```

```powershell
cd abhishek\file_handling
python file_write.py
```

## Saving homework to GitHub

```powershell
git add abhishek
git commit -m "H/w: <what you did>"
git push
```
