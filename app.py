import ttkbootstrap as tb # type: ignore
from UI.login_ui import LoginUI

# Main application window
app = tb.Window(themename="darkly")
app.title("FitTrack Pro")
app.geometry("1000x600")

# Start the login screen first, then hand control over to the dashboard
LoginUI(app)

# Run the application
app.mainloop()