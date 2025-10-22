# Basic Instructions

Virtual Environment

`python -m venv venv`

Initialize git repo

`git init`

---
Ensure a .gitignore at root level and type to ensure that it is not included in commits

```venv```

---

## Let IDE know what interperter you are using

`ctrl + shift + p`

You might have to type Select Interpreter and choose it.

- terminate terminal
- open it again
- and you should see (venv) start the terminal

## Install Modules

`pip install flask`

## Have Requirements.txt?

Make and enter the project folder

```bash
mkdir ExampleProject && cd ExampleProject
```

Create a virtual environment

```bash
python -m venv venv
```

Activate it choosing one:

- PowerShell → `.\venv\Scripts\Activate.ps1` **Best**

- CMD → `.\venv\Scripts\activate.bat`

Install dependencies

```bash
pip install -r requirements.txt
```

Verify with  

```bash
pip list
```

Start Flask

```bash
flask run
```
