def open_application(app_name):
    # TODO: Implement application opening logic
    pass

def shutdown():
    import os
    os.system("shutdown /s /t 1")

def open_chrome():
    import subprocess
    path = "C:\\Program Files\\Google\\Chrome\\Application\\chrome.exe"
    subprocess.Popen([path])

def open_notepad():
    import subprocess
    subprocess.Popen(["notepad.exe"])

def open_calculator():
    import subprocess
    subprocess.Popen(["calc.exe"])

def open_paint():
    import subprocess
    subprocess.Popen(["mspaint.exe"])

def open_folder(folder_name):
    import os
    user_folder = os.path.expanduser("~")
    folder_path = os.path.join(user_folder, folder_name)
    if os.path.exists(folder_path):
        os.startfile(folder_path)
    else:
        return "Sorry, I can't find that folder."

