"""Main entry point for Screenshot Organizer."""
import sys
from pathlib import Path
from datetime import datetime
import json

import config
import organizer
import gui


def load_last_run_date() -> datetime:
    """Load the last run date from timestamp file."""
    if not config.TIMESTAMP_FILE.exists():
        return None
    
    try:
        with open(config.TIMESTAMP_FILE, 'r') as f:
            data = json.load(f)
            date_str = data.get('last_run_date')
            if date_str:
                return datetime.fromisoformat(date_str)
    except (json.JSONDecodeError, ValueError, IOError):
        pass
    
    return None


def save_last_run_date(date: datetime):
    """Save the current run date to timestamp file."""
    try:
        data = {
            'last_run_date': date.isoformat()
        }
        with open(config.TIMESTAMP_FILE, 'w') as f:
            json.dump(data, f)
    except IOError:
        pass


def is_first_run_today() -> bool:
    """Check if this is the first run of the day."""
    last_run = load_last_run_date()
    if last_run is None:
        return True
    
    today = datetime.now().date()
    last_run_date = last_run.date()
    
    return today > last_run_date


def main():
    """Main function to organize screenshots."""
    # Check if this is the first run of the day
    if not is_first_run_today():
        # Already ran today, exit silently
        sys.exit(0)
    
    # Ensure destination directory exists
    config.DEST_DIR.mkdir(parents=True, exist_ok=True)
    
    # Organize screenshots
    organized_count, errors = organizer.organize_screenshots(
        config.SOURCE_DIR,
        config.DEST_DIR,
        config.IMAGE_EXTENSIONS
    )
    
    # Save current run date
    save_last_run_date(datetime.now())
    
    # Show GUI summary if any files were organized or if there were errors
    if organized_count > 0 or errors:
        gui.show_summary(organized_count, errors)
    
    sys.exit(0)


if __name__ == "__main__":
    main()

