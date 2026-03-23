#!/usr/bin/env python3
"""
WeedWatch GUI Launcher
Simple script to launch the WeedWatch GUI application
"""

import os
import sys
import subprocess

def main():
    # Get the directory of this script
    script_dir = os.path.dirname(os.path.abspath(__file__))
    gui_script = os.path.join(script_dir, "CLI app", "GuiApp.py")
    
    if not os.path.exists(gui_script):
        print("❌ Error: GuiApp.py not found in CLI app directory")
        return 1
    
    print("🌿 Starting WeedWatch GUI...")
    print(f"📁 Script location: {gui_script}")
    
    try:
        # Change to the CLI app directory and run the GUI
        cli_dir = os.path.join(script_dir, "CLI app")
        os.chdir(cli_dir)
        subprocess.run([sys.executable, "GuiApp.py"])
    except KeyboardInterrupt:
        print("\n👋 WeedWatch GUI closed by user")
    except Exception as e:
        print(f"❌ Error running GUI: {e}")
        return 1
    
    return 0

if __name__ == "__main__":
    sys.exit(main())