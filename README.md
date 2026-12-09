# Steps to create a Django Project

1. Create a folder for the new project
2. Open VS code and a terminal at that project (or any other ID)
3. Create the virtual environment 
    -Mac: python3 -m venv venv
    -Windows: python -m venv venv
4. Activate the venv
    -Mac: source venv/bin/activate
5. Install the required dependencies
    Both: pip3 install django
6. Generate a requirement.txt file
    -Both OS: pip3 freeze > requirements.txt (pip3 if you're on a MAC)
7. Create the djamngo project (One time only command)
    -Both OS: django-admin startproject config .
8. Update settings.py to recognize **static** and **templates** folders
    **Expectation is:** templates and static folders are created
    8.1. Inside of static you can create three subfolders called js, css and images
9. Adding misc files: .gitignore, README.md

## Django Subcommands
1. To create a django app:

--Both OS: python manage.py startapp APP_NAME (python3 if you're on a MAC)

2. To verify if we have issues/errors:
    -Both OS: python manage.py check

3.When you finish a model and you django to detect changes and create migrations files (MODEL):
    -Both OS: python manage.py makemigrations

4. To apply those migrations against the database:
    

1. Create a new django app called 'accounts' and configure it inside of settings.py.

2. Also create a new urls.py inside of the new app and link it inside the parent urls.py
    2.1 Name of the parent url should be "accounts/"