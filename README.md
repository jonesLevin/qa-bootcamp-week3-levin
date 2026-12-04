
## You need

Python 3.9 or newer. Check with `python3 --version` (on Windows: `python --version`).

## Set up

Create a virtual environment in the project folder:

```bash
python3 -m venv venv
```

Activate it.

Install the packages:

```bash
pip install -r requirements.txt
```

## Run the tests

```bash
pytest
```

## What's New 
1. `sql/data-quality.sql` - This is an SQL script with queries to the `shop.db` database 
2. `python_basics` - Folder has two files `dictionaries.py` and  `functions.py` that show my follow-along on the python topics in the bootcamp
3. `src/profile_validator.py` - This function implements the profile validator task we covered in week2 converted to Python.

## What `strict=True` does

With strict=True, if a test marked xfail unexpectedly passes, pytest reports it as a failure and fails the run, which is useful for a known defect because it alerts us that the bug has been fixed