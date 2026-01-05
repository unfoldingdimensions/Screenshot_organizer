"""Setup script to configure autorun on Windows startup."""
import os
import sys
import subprocess
import ctypes
from pathlib import Path


def is_admin():
    """Check if the script is running with administrator privileges."""
    try:
        return ctypes.windll.shell32.IsUserAnAdmin()
    except:
        return False


def create_task_scheduler_entry():
    """Create a Windows Task Scheduler entry to run the script on startup."""
    script_path = Path(__file__).parent / "screenshot_organizer.py"
    script_path = script_path.resolve()
    
    # Get Python executable
    python_exe = sys.executable
    
    # Task name
    task_name = "ScreenshotOrganizer"
    
    # Create the task using schtasks command
    command = [
        "schtasks",
        "/Create",
        "/TN", task_name,
        "/TR", f'"{python_exe}" "{script_path}"',
        "/SC", "ONLOGON",  # Run on user logon
        "/F",  # Force creation (overwrite if exists)
        "/RL", "LIMITED"  # Run with limited privileges
    ]
    
    try:
        result = subprocess.run(
            command,
            capture_output=True,
            text=True,
            check=True
        )
        print("✓ Task Scheduler entry created successfully!")
        print(f"  Task Name: {task_name}")
        print(f"  Script: {script_path}")
        print(f"  Trigger: On user logon")
        return True
    except subprocess.CalledProcessError as e:
        error_msg = e.stderr.strip() if e.stderr else str(e)
        print(f"✗ Error creating Task Scheduler entry:")
        print(f"  {error_msg}")
        
        if "Access is denied" in error_msg or "denied" in error_msg.lower():
            print()
            print("⚠ Administrator privileges required!")
            print()
            print("To fix this, run the script as Administrator:")
            print("  1. Right-click on PowerShell or Command Prompt")
            print("  2. Select 'Run as Administrator'")
            print("  3. Navigate to the project directory")
            print("  4. Run: python setup_autorun.py")
            print()
            print("Alternatively, use the provided 'setup_as_admin.bat' file")
            print("by right-clicking it and selecting 'Run as Administrator'")
        
        return False
    except Exception as e:
        print(f"✗ Unexpected error: {str(e)}")
        return False


def remove_task_scheduler_entry():
    """Remove the Windows Task Scheduler entry."""
    task_name = "ScreenshotOrganizer"
    
    command = [
        "schtasks",
        "/Delete",
        "/TN", task_name,
        "/F"  # Force deletion
    ]
    
    try:
        subprocess.run(
            command,
            capture_output=True,
            text=True,
            check=True
        )
        print(f"✓ Task Scheduler entry '{task_name}' removed successfully!")
        return True
    except subprocess.CalledProcessError as e:
        print(f"✗ Error removing Task Scheduler entry:")
        print(f"  {e.stderr}")
        return False
    except Exception as e:
        print(f"✗ Unexpected error: {str(e)}")
        return False


def main():
    """Main setup function."""
    print("Screenshot Organizer - Autorun Setup")
    print("=" * 40)
    print()
    
    # Check for admin privileges
    if not is_admin():
        print("⚠ Warning: Not running as Administrator")
        print("Task Scheduler requires administrator privileges.")
        print()
        print("Please run this script as Administrator:")
        print("  1. Right-click PowerShell/Command Prompt")
        print("  2. Select 'Run as Administrator'")
        print("  3. Navigate to: E:\\New Personal Projects\\Screenshot_organizer")
        print("  4. Run: python setup_autorun.py")
        print()
        print("Or use 'setup_as_admin.bat' (right-click -> Run as Administrator)")
        print()
        
        response = input("Continue anyway? (may fail) (y/n): ").strip().lower()
        if response != 'y':
            print("Setup cancelled.")
            return
        print()
    
    if len(sys.argv) > 1 and sys.argv[1] == "remove":
        print("Removing autorun entry...")
        remove_task_scheduler_entry()
    else:
        print("Setting up autorun on Windows startup...")
        print()
        print("This will create a Task Scheduler entry that runs the")
        print("screenshot organizer on user logon (first startup of the day).")
        print()
        
        response = input("Continue? (y/n): ").strip().lower()
        if response == 'y':
            print()
            create_task_scheduler_entry()
        else:
            print("Setup cancelled.")


if __name__ == "__main__":
    main()

