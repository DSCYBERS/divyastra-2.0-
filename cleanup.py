#!/usr/bin/env python3
"""
DIVYASTRA Cleanup Script
Removes unnecessary files and simplifies the project structure
"""

import os
import shutil
from pathlib import Path

def cleanup_project():
    """Clean up unnecessary files and directories"""
    print("🧹 Cleaning up DIVYASTRA project...")
    
    # Files to remove (if they exist)
    files_to_remove = [
        "setup_system.py",
        "enhanced_demo.py", 
        "start_divyastra.py",
        "README_ENHANCED.md",
        "divyastra_setup.log",
        "divyastra_config.json",
        ".env"
    ]
    
    # Directories to clean (keep structure but remove contents)
    dirs_to_clean = [
        "reports",
        "evidence",
        "logs"
    ]
    
    # Remove unnecessary files
    for file_name in files_to_remove:
        file_path = Path(file_name)
        if file_path.exists():
            try:
                file_path.unlink()
                print(f"✅ Removed: {file_name}")
            except Exception as e:
                print(f"❌ Could not remove {file_name}: {e}")
    
    # Clean directories but keep structure
    for dir_name in dirs_to_clean:
        dir_path = Path(dir_name)
        if dir_path.exists() and dir_path.is_dir():
            try:
                shutil.rmtree(dir_path)
                dir_path.mkdir(exist_ok=True)
                print(f"✅ Cleaned: {dir_name}/")
            except Exception as e:
                print(f"❌ Could not clean {dir_name}: {e}")
    
    # Rename updated README to main README
    updated_readme = Path("README_UPDATED.md")
    main_readme = Path("README.md")
    
    if updated_readme.exists():
        try:
            if main_readme.exists():
                main_readme.unlink()
            updated_readme.rename(main_readme)
            print("✅ Updated README.md with comprehensive version")
        except Exception as e:
            print(f"❌ Could not update README: {e}")
    
    # Clean up other README variants
    readme_variants = ["README_CLEAN.md", "README_ENHANCED.md"]
    for readme_file in readme_variants:
        readme_path = Path(readme_file)
        if readme_path.exists():
            try:
                readme_path.unlink()
                print(f"✅ Removed: {readme_file}")
            except Exception as e:
                print(f"❌ Could not remove {readme_file}: {e}")
    
    # Create .gitignore for clean project
    gitignore_content = """# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# Virtual environments
venv/
env/
ENV/

# IDE
.vscode/
.idea/
*.swp
*.swo

# DIVYASTRA specific
reports/*.json
evidence/
logs/
*.log
.env
divyastra_config.json

# OS
.DS_Store
Thumbs.db
"""
    
    try:
        with open(".gitignore", "w") as f:
            f.write(gitignore_content)
        print("✅ Created .gitignore")
    except Exception as e:
        print(f"❌ Could not create .gitignore: {e}")
    
    print("\n🎉 Cleanup completed!")
    print("\n📋 Clean project structure:")
    print("├── simple_divyastra.py    # Main execution file")
    print("├── requirements.txt       # Minimal dependencies")
    print("├── README.md             # Clean documentation")
    print("├── agents/               # Advanced agents (optional)")
    print("└── reports/              # Generated reports")
    print("\n🚀 Ready to use: python simple_divyastra.py")

if __name__ == "__main__":
    cleanup_project()