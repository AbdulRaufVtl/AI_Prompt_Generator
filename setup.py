#!/usr/bin/env python3
"""
Setup script for AI Prompt Generator

This script helps users set up and run the AI Prompt Generator application.
"""

import sys
import subprocess
import os
from pathlib import Path

def check_python_version():
    """Check if Python version is compatible"""
    if sys.version_info < (3, 7):
        print("❌ Error: Python 3.7 or higher is required")
        print(f"Current version: {sys.version}")
        return False
    print(f"✅ Python version check passed: {sys.version}")
    return True

def check_dependencies():
    """Check if all required modules are available"""
    required_modules = [
        'tkinter', 'json', 'logging', 'random', 
        'datetime', 'pathlib', 'threading'
    ]
    
    missing_modules = []
    for module in required_modules:
        try:
            __import__(module)
            print(f"✅ {module} - OK")
        except ImportError:
            missing_modules.append(module)
            print(f"❌ {module} - Missing")
    
    if missing_modules:
        print(f"\n❌ Missing required modules: {', '.join(missing_modules)}")
        if 'tkinter' in missing_modules:
            print("Note: tkinter might need to be installed separately on some Linux distributions")
            print("Try: sudo apt-get install python3-tk (Ubuntu/Debian)")
        return False
    
    print("\n✅ All dependencies are available!")
    return True

def run_application():
    """Run the main application"""
    script_path = Path(__file__).parent / "enhanced_prompt_generator.py"
    
    if not script_path.exists():
        print("❌ Error: enhanced_prompt_generator.py not found")
        return False
    
    print("\n🚀 Starting AI Prompt Generator...")
    try:
        subprocess.run([sys.executable, str(script_path)], check=True)
        return True
    except subprocess.CalledProcessError as e:
        print(f"❌ Error running application: {e}")
        return False
    except KeyboardInterrupt:
        print("\n👋 Application closed by user")
        return True

def main():
    """Main setup function"""
    print("🎯 AI Prompt Generator Setup")
    print("=" * 40)
    
    # Check Python version
    if not check_python_version():
        sys.exit(1)
    
    print("\n📦 Checking dependencies...")
    if not check_dependencies():
        sys.exit(1)
    
    print("\n" + "=" * 40)
    response = input("🎮 Would you like to run the application now? (y/n): ").lower().strip()
    
    if response in ['y', 'yes']:
        run_application()
    else:
        print("\n✅ Setup complete! Run 'python enhanced_prompt_generator.py' when ready.")

if __name__ == "__main__":
    main()
