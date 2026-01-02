# FastApi

To install fastapi in only your project, create a virtual environment and then install fastapi
1. python -m venv <venv_name> - A folder will be create with the venv name - myenv (in this case)
2. In Scripts of myenv folder, you'll see 'activate.bat'. This file path can be use to activate the virtual environment if using cmd. 'Activate.ps1' path can be used to activate venv on powershell.
3. Once you enter the myenv, do 'pip install fastapi uvicorn
4. Once it is installed, you can check the same using 'pip list'
5. Then you can run your main/fastapi file by 'uvicorn main:app'[in this case]

If you want some good UI to test your APIs, we can use Swagger. In other frameworks we need to add swagger, but in fastapi it comes by default. To use it, at the end of localhost url give /docs

6. To add DB, use 'pip install sqlalchemy psycopg2'. You can verify the same in pip list - you should have sqlalchemy and psycopg2. Install postgresql and check pgadmin

7. You can create a separate file for database connections -
a. Create an engine for your DB.
b. Create a session for your DB engine.

8. You can create a separate file for database models/tables -> Define the model classes/tables.
9. In your main file, bind the engine so that it can create the tables.
10. Now you have connected your database and are ready to perform the operations on db. To connect to the DB, get the session in the file using 'db = session()' and you can perform operations like add and commit
11. Calling 'db = session()' everytime is not a good option. Hence, you call it once and inject it to all methods.

12. To allow CORS, follow main.py 'app.add_middleware' section