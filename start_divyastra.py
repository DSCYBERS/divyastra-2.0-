#!/usr/bin/env python3
"""
DIVYASTRA Startup Script
This script ensures complete setup before launching the main application
"""

import sys
import asyncio
from pathlib import Path

def main():
    """Main startup script"""
    print("🚀 DIVYASTRA - Next-Generation AI-Powered Web Penetration Testing Suite")
    print("=" * 80)
    print()
    
    try:
        # Run the enhanced demo with setup verification
        from enhanced_demo import main as enhanced_main
        return asyncio.run(enhanced_main())
        
    except ImportError as e:
        print(f"❌ Import error: {str(e)}")
        print("Please ensure all dependencies are installed.")
        print("Run: pip install -r requirements.txt")
        return False
    except Exception as e:
        print(f"❌ Startup failed: {str(e)}")
        return False

if __name__ == "__main__":
    success = main()
    sys.exit(0 if success else 1)