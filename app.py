import ttkbootstrap as tb # type: ignore
from UI.login_ui import LoginUI

import os
from utils.resource_path import get_writable_path

folders = [
    "member_photos",
    "reports",
    "reports/pdf",
    "reports/excel",
    "reports/csv",
    "receipts",
    "temp",
    "logos"
]

for folder in folders:
    os.makedirs(get_writable_path(folder), exist_ok=True) 

# Main application window
app = tb.Window(themename="darkly")
app.title("FitTrack Pro")
app.geometry("1000x600")

# Start the login screen first, then hand control over to the dashboard
LoginUI(app)

# Run the application
app.mainloop()