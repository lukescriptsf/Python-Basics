import customtkinter as ctk

# 1. Set the appearance mode (Light, Dark, or System)
ctk.set_appearance_mode("System")
ctk.set_default_color_theme("blue") 

# 2. Create the main application window
app = ctk.CTk()
app.title("Hello World App")
app.geometry("400x200")

# 3. Define the function that runs when the button is clicked
def button_click():
    label.configure(text="Hello, CustomTkinter!")

# 4. Create and place UI elements (Widgets)
label = ctk.CTkLabel(app, text="Welcome to my first app!", font=("Arial", 18))
label.pack(pady=20)

button = ctk.CTkButton(app, text="Click Me", command=button_click)
button.pack(pady=10)

# 5. Start the application loop to keep the window open
app.mainloop()