import os
import threading
import webbrowser

def run_server():
    os.system("py -3.11 manage.py runserver")

if __name__ == "__main__":
    threading.Thread(target=run_server).start()
    webbrowser.open("http://127.0.0.1:8000/")

py -3.11 -m PyInstaller --onefile --noconsole app.py
