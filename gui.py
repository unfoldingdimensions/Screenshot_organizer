"""GUI components for the Screenshot Organizer."""
import tkinter as tk
from tkinter import ttk
from datetime import datetime


class SummaryWindow:
    """Popup window showing organization summary."""
    
    def __init__(self, count: int, errors: list = None):
        """
        Initialize the summary window.
        
        Args:
            count: Number of screenshots organized
            errors: List of error messages (optional)
        """
        self.count = count
        self.errors = errors or []
        self.root = None
        self._create_window()
    
    def _create_window(self):
        """Create and configure the summary window."""
        self.root = tk.Tk()
        self.root.title("Screenshot Organizer")
        self.root.resizable(False, False)
        
        # Center the window on screen
        self.root.update_idletasks()
        width = 400
        height = 200
        x = (self.root.winfo_screenwidth() // 2) - (width // 2)
        y = (self.root.winfo_screenheight() // 2) - (height // 2)
        self.root.geometry(f"{width}x{height}+{x}+{y}")
        
        # Make window stay on top
        self.root.attributes('-topmost', True)
        
        # Create main frame
        main_frame = ttk.Frame(self.root, padding="20")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Title
        title_label = ttk.Label(
            main_frame,
            text="Screenshots Organized",
            font=("Arial", 14, "bold")
        )
        title_label.grid(row=0, column=0, pady=(0, 15))
        
        # Count display
        count_text = f"{self.count} screenshot{'s' if self.count != 1 else ''} organized"
        count_label = ttk.Label(
            main_frame,
            text=count_text,
            font=("Arial", 12)
        )
        count_label.grid(row=1, column=0, pady=(0, 10))
        
        # Date and time
        current_time = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        time_label = ttk.Label(
            main_frame,
            text=f"Date: {current_time}",
            font=("Arial", 9),
            foreground="gray"
        )
        time_label.grid(row=2, column=0, pady=(0, 15))
        
        # Error messages (if any)
        if self.errors:
            error_frame = ttk.Frame(main_frame)
            error_frame.grid(row=3, column=0, pady=(0, 10), sticky=(tk.W, tk.E))
            
            error_label = ttk.Label(
                error_frame,
                text=f"{len(self.errors)} error(s) occurred",
                font=("Arial", 9),
                foreground="red"
            )
            error_label.grid(row=0, column=0)
        
        # OK button
        ok_button = ttk.Button(
            main_frame,
            text="OK",
            command=self._close_window,
            width=15
        )
        ok_button.grid(row=4, column=0, pady=(10, 0))
        
        # Auto-close after 5 seconds
        self.root.after(5000, self._close_window)
        
        # Focus on window
        self.root.focus_force()
    
    def _close_window(self):
        """Close the window."""
        if self.root:
            self.root.destroy()
    
    def show(self):
        """Display the window and wait for user interaction."""
        if self.root:
            self.root.mainloop()


def show_summary(count: int, errors: list = None):
    """
    Show a summary popup window.
    
    Args:
        count: Number of screenshots organized
        errors: List of error messages (optional)
    """
    window = SummaryWindow(count, errors)
    window.show()

