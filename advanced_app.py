import tkinter as tk
from tkinter import ttk, messagebox
import random

class AdvancedHelloWorldApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Advanced Hello World App")
        self.root.geometry("600x500")
        self.root.configure(bg='#f0f0f0')
        
        # Configure styles
        self.setup_styles()
        
        # Create UI elements
        self.create_widgets()
        
        # Counter for interactions
        self.click_count = 0
        
    def setup_styles(self):
        """Configure custom styles for the application"""
        self.style = ttk.Style()
        self.style.configure("Title.TLabel", font=("Arial", 20, "bold"), foreground="#2c3e50")
        self.style.configure("Subtitle.TLabel", font=("Arial", 12), foreground="#7f8c8d")
        self.style.configure("Custom.TButton", font=("Arial", 10), padding=6)
        
    def create_widgets(self):
        """Create all UI widgets"""
        # Main frame
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title
        title_label = ttk.Label(main_frame, text="Advanced Hello World", style="Title.TLabel")
        title_label.pack(pady=(0, 10))
        
        # Subtitle
        subtitle_label = ttk.Label(main_frame, text="An enhanced GUI application with interactive features", 
                                  style="Subtitle.TLabel")
        subtitle_label.pack(pady=(0, 30))
        
        # Hello World display area
        self.display_frame = ttk.LabelFrame(main_frame, text="Display Area", padding="15")
        self.display_frame.pack(fill=tk.X, pady=(0, 20))
        
        self.message_label = ttk.Label(self.display_frame, text="Hello World!", 
                                      font=("Arial", 16, "bold"), foreground="#3498db")
        self.message_label.pack(pady=10)
        
        # Color control section
        color_frame = ttk.LabelFrame(main_frame, text="Text Customization", padding="15")
        color_frame.pack(fill=tk.X, pady=(0, 20))
        
        # Color buttons
        color_button_frame = ttk.Frame(color_frame)
        color_button_frame.pack()
        
        colors = [("Red", "#e74c3c"), ("Blue", "#3498db"), ("Green", "#2ecc71"), 
                 ("Purple", "#9b59b6"), ("Orange", "#e67e22")]
                 
        for color_name, color_value in colors:
            btn = ttk.Button(color_button_frame, text=color_name, 
                            command=lambda c=color_value: self.change_color(c),
                            style="Custom.TButton")
            btn.pack(side=tk.LEFT, padx=5)
            
        # Font size controls
        size_frame = ttk.Frame(color_frame)
        size_frame.pack(pady=(15, 0))
        
        ttk.Label(size_frame, text="Font Size:").pack(side=tk.LEFT)
        
        self.size_var = tk.StringVar(value="16")
        size_spinbox = ttk.Spinbox(size_frame, from_=10, to=30, width=5, 
                                  textvariable=self.size_var, command=self.change_size)
        size_spinbox.pack(side=tk.LEFT, padx=10)
        
        # Interaction counter
        self.counter_label = ttk.Label(main_frame, text="Interactions: 0", 
                                      font=("Arial", 10), foreground="#7f8c8d")
        self.counter_label.pack(pady=(0, 10))
        
        # Action buttons
        button_frame = ttk.Frame(main_frame)
        button_frame.pack(pady=10)
        
        ttk.Button(button_frame, text="Random Message", 
                  command=self.random_message, style="Custom.TButton").pack(side=tk.LEFT, padx=5)
                  
        ttk.Button(button_frame, text="Reset", 
                  command=self.reset_message, style="Custom.TButton").pack(side=tk.LEFT, padx=5)
                  
        ttk.Button(button_frame, text="About", 
                  command=self.show_about, style="Custom.TButton").pack(side=tk.LEFT, padx=5)
                  
        # Clickable message area
        self.clickable_area = tk.Text(main_frame, height=4, wrap=tk.WORD)
        self.clickable_area.pack(fill=tk.X, pady=(20, 0))
        self.clickable_area.insert(tk.END, "Click here to interact with the text area!\nTry selecting this text or adding your own content.")
        self.clickable_area.bind("<Button-1>", self.text_clicked)
        
    def change_color(self, color):
        """Change the color of the main message"""
        self.message_label.configure(foreground=color)
        self.update_counter()
        
    def change_size(self):
        """Change the font size of the main message"""
        try:
            size = int(self.size_var.get())
            current_font = self.message_label.cget("font")
            if isinstance(current_font, str):
                # Simple case
                self.message_label.configure(font=("Arial", size, "bold"))
            else:
                # More complex font object
                font_config = list(current_font)
                font_config[1] = size
                self.message_label.configure(font=font_config)
        except ValueError:
            pass  # Invalid size value
        self.update_counter()
        
    def random_message(self):
        """Display a random greeting message"""
        messages = [
            "Hello World!",
            "Greetings, Earthling!",
            "Welcome to the Application!",
            "Have a Great Day!",
            "Hello, Universe!",
            "Greetings and Salutations!",
            "Welcome Aboard!",
            "Salve Mundi!"
        ]
        self.message_label.configure(text=random.choice(messages))
        self.update_counter()
        
    def reset_message(self):
        """Reset to the default message"""
        self.message_label.configure(text="Hello World!", foreground="#3498db")
        self.size_var.set("16")
        self.change_size()
        self.click_count = 0
        self.counter_label.configure(text="Interactions: 0")
        
    def show_about(self):
        """Show information about the application"""
        messagebox.showinfo("About", "Advanced Hello World App\nVersion 1.0\n\nA more feature-rich version of the classic Hello World application.\n\nFeatures:\n- Color changing\n- Font resizing\n- Random messages\n- Interactive text area")
        
    def text_clicked(self, event=None):
        """Handle clicks in the text area"""
        self.clickable_area.tag_add(tk.SEL, "1.0", tk.END)
        self.update_counter()
        
    def update_counter(self):
        """Update the interaction counter"""
        self.click_count += 1
        self.counter_label.configure(text=f"Interactions: {self.click_count}")

def main():
    root = tk.Tk()
    app = AdvancedHelloWorldApp(root)
    root.mainloop()

if __name__ == "__main__":
    main()
