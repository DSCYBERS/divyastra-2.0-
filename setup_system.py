# DIVYASTRA Setup and Verification System
# This module handles initial setup, requirement verification, and configuration validation

import os
import sys
import json
import subprocess
import asyncio
from pathlib import Path
from typing import Dict, List, Optional, Tuple
import importlib.util
import platform
import shutil
import logging
from urllib.parse import urlparse
import re

class DivyastraSetup:
    """Comprehensive setup and verification system for DIVYASTRA"""
    
    def __init__(self):
        self.config = {}
        self.requirements_met = False
        self.setup_complete = False
        self.logger = self._setup_logging()
        
    def _setup_logging(self):
        """Setup logging for setup process"""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(levelname)s - %(message)s',
            handlers=[
                logging.StreamHandler(),
                logging.FileHandler('divyastra_setup.log')
            ]
        )
        return logging.getLogger(__name__)
    
    async def run_complete_setup(self) -> bool:
        """Run complete setup and verification process"""
        print("🚀 DIVYASTRA - Next-Generation AI-Powered Web Penetration Testing Suite")
        print("=" * 80)
        print("Welcome! Let's set up your DIVYASTRA environment...")
        print()
        
        try:
            # Step 1: System Requirements Check
            if not await self._check_system_requirements():
                return False
            
            # Step 2: Python Dependencies Check
            if not await self._check_python_dependencies():
                return False
            
            # Step 3: External Tools Check
            if not await self._check_external_tools():
                return False
            
            # Step 4: API Keys Configuration
            if not await self._configure_api_keys():
                return False
            
            # Step 5: Target Configuration
            if not await self._configure_targets():
                return False
            
            # Step 6: Advanced Settings
            if not await self._configure_advanced_settings():
                return False
            
            # Step 7: Verify Complete Setup
            if not await self._verify_complete_setup():
                return False
            
            # Step 8: Save Configuration
            if not await self._save_configuration():
                return False
            
            self.setup_complete = True
            self._display_setup_summary()
            return True
            
        except KeyboardInterrupt:
            print("\n❌ Setup cancelled by user.")
            return False
        except Exception as e:
            self.logger.error(f"Setup failed: {str(e)}")
            print(f"❌ Setup failed: {str(e)}")
            return False
    
    async def _check_system_requirements(self) -> bool:
        """Check system requirements and compatibility"""
        print("🔍 Checking System Requirements...")
        print("-" * 40)
        
        # Check Python version
        python_version = sys.version_info
        if python_version < (3, 8):
            print(f"❌ Python 3.8+ required. Current: {python_version.major}.{python_version.minor}")
            return False
        print(f"✅ Python version: {python_version.major}.{python_version.minor}.{python_version.micro}")
        
        # Check OS compatibility
        os_name = platform.system()
        print(f"✅ Operating System: {os_name} {platform.release()}")
        
        # Check available memory
        try:
            import psutil
            memory = psutil.virtual_memory()
            memory_gb = memory.total / (1024**3)
            if memory_gb < 4:
                print(f"⚠️  Low memory detected: {memory_gb:.1f}GB (4GB+ recommended)")
            else:
                print(f"✅ Available memory: {memory_gb:.1f}GB")
        except ImportError:
            print("⚠️  Cannot check memory (psutil not installed)")
        
        # Check disk space
        try:
            disk_usage = shutil.disk_usage(Path.cwd())
            free_gb = disk_usage.free / (1024**3)
            if free_gb < 2:
                print(f"❌ Insufficient disk space: {free_gb:.1f}GB (2GB+ required)")
                return False
            print(f"✅ Free disk space: {free_gb:.1f}GB")
        except Exception:
            print("⚠️  Cannot check disk space")
        
        print()
        return True
    
    async def _check_python_dependencies(self) -> bool:
        """Check and install Python dependencies"""
        print("📦 Checking Python Dependencies...")
        print("-" * 40)
        
        required_packages = [
            'httpx', 'playwright', 'openai', 'requests', 'beautifulsoup4',
            'numpy', 'pandas', 'pyyaml', 'loguru', 'dnspython',
            'python-nmap', 'netaddr', 'cryptography', 'paramiko',
            'scapy', 'pyopenssl', 'reportlab', 'jinja2', 'markdown',
            'asyncio', 'aiohttp'
        ]
        
        missing_packages = []
        
        for package in required_packages:
            try:
                if package == 'python-nmap':
                    import nmap
                elif package == 'beautifulsoup4':
                    import bs4
                elif package == 'pyopenssl':
                    import OpenSSL
                else:
                    __import__(package.replace('-', '_'))
                print(f"✅ {package}")
            except ImportError:
                print(f"❌ {package} - Missing")
                missing_packages.append(package)
        
        if missing_packages:
            print(f"\n⚠️  Missing packages: {', '.join(missing_packages)}")
            install = input("Would you like to install missing packages? (y/n): ").lower().strip()
            
            if install == 'y':
                return await self._install_dependencies(missing_packages)
            else:
                print("❌ Cannot continue without required dependencies.")
                return False
        
        print("✅ All Python dependencies satisfied")
        print()
        return True
    
    async def _install_dependencies(self, packages: List[str]) -> bool:
        """Install missing Python dependencies"""
        print("📥 Installing dependencies...")
        
        try:
            # Install from requirements.txt first
            req_file = Path("requirements.txt")
            if req_file.exists():
                process = await asyncio.create_subprocess_exec(
                    sys.executable, "-m", "pip", "install", "-r", "requirements.txt",
                    stdout=asyncio.subprocess.PIPE,
                    stderr=asyncio.subprocess.PIPE
                )
                stdout, stderr = await process.communicate()
                
                if process.returncode == 0:
                    print("✅ Requirements installed from requirements.txt")
                else:
                    print(f"⚠️  Warning: {stderr.decode()}")
            
            # Install individual packages if needed
            for package in packages:
                print(f"Installing {package}...")
                process = await asyncio.create_subprocess_exec(
                    sys.executable, "-m", "pip", "install", package,
                    stdout=asyncio.subprocess.PIPE,
                    stderr=asyncio.subprocess.PIPE
                )
                stdout, stderr = await process.communicate()
                
                if process.returncode == 0:
                    print(f"✅ {package} installed")
                else:
                    print(f"❌ Failed to install {package}: {stderr.decode()}")
                    return False
            
            # Install Playwright browsers
            print("Installing Playwright browsers...")
            process = await asyncio.create_subprocess_exec(
                sys.executable, "-m", "playwright", "install",
                stdout=asyncio.subprocess.PIPE,
                stderr=asyncio.subprocess.PIPE
            )
            await process.communicate()
            
            if process.returncode == 0:
                print("✅ Playwright browsers installed")
            else:
                print("⚠️  Playwright browsers installation may have issues")
            
            return True
            
        except Exception as e:
            print(f"❌ Installation failed: {str(e)}")
            return False
    
    async def _check_external_tools(self) -> bool:
        """Check for external security tools"""
        print("🔧 Checking External Tools...")
        print("-" * 40)
        
        tools = {
            'nmap': 'Network scanning',
            'semgrep': 'Static analysis (optional)',
            'git': 'Version control',
            'curl': 'HTTP testing',
            'python3': 'Python interpreter'
        }
        
        available_tools = {}
        
        for tool, description in tools.items():
            if shutil.which(tool):
                print(f"✅ {tool} - {description}")
                available_tools[tool] = True
            else:
                print(f"❌ {tool} - {description} (Not found)")
                available_tools[tool] = False
        
        # Check critical tools
        if not available_tools.get('python3', False):
            print("❌ Python3 is required but not found in PATH")
            return False
        
        if not available_tools.get('nmap', False):
            print("⚠️  Nmap not found - network scanning features will be limited")
            install_nmap = input("Would you like guidance on installing nmap? (y/n): ").lower().strip()
            if install_nmap == 'y':
                self._show_nmap_installation_guide()
        
        self.config['available_tools'] = available_tools
        print()
        return True
    
    def _show_nmap_installation_guide(self):
        """Show installation guide for nmap"""
        os_name = platform.system()
        print("\n📋 Nmap Installation Guide:")
        
        if os_name == "Windows":
            print("Windows: Download from https://nmap.org/download.html")
        elif os_name == "Darwin":  # macOS
            print("macOS: brew install nmap")
        elif os_name == "Linux":
            print("Ubuntu/Debian: sudo apt-get install nmap")
            print("CentOS/RHEL: sudo yum install nmap")
        print()
    
    async def _configure_api_keys(self) -> bool:
        """Configure API keys for enhanced features"""
        print("🔑 API Keys Configuration...")
        print("-" * 40)
        print("Configure API keys for enhanced features (all optional):")
        print()
        
        api_configs = {
            'OPENAI_API_KEY': {
                'description': 'OpenAI API for AI-powered analysis',
                'required': False,
                'validate': self._validate_openai_key
            },
            'SHODAN_API_KEY': {
                'description': 'Shodan API for reconnaissance',
                'required': False,
                'validate': self._validate_shodan_key
            },
            'CENSYS_API_ID': {
                'description': 'Censys API ID for certificate data',
                'required': False,
                'validate': None
            },
            'CENSYS_API_SECRET': {
                'description': 'Censys API Secret',
                'required': False,
                'validate': None
            }
        }
        
        api_keys = {}
        
        for key_name, config in api_configs.items():
            current_value = os.getenv(key_name, '')
            
            print(f"{config['description']}:")
            if current_value:
                print(f"  Current: {current_value[:10]}...{current_value[-4:]}")
                use_current = input("  Use current value? (y/n): ").lower().strip()
                if use_current == 'y':
                    api_keys[key_name] = current_value
                    continue
            
            new_value = input(f"  Enter {key_name} (press Enter to skip): ").strip()
            
            if new_value:
                if config['validate']:
                    if await config['validate'](new_value):
                        api_keys[key_name] = new_value
                        print("  ✅ API key validated")
                    else:
                        print("  ❌ API key validation failed")
                        continue
                else:
                    api_keys[key_name] = new_value
            print()
        
        # Set environment variables
        for key, value in api_keys.items():
            os.environ[key] = value
        
        self.config['api_keys'] = api_keys
        print(f"✅ Configured {len(api_keys)} API keys")
        print()
        return True
    
    async def _validate_openai_key(self, api_key: str) -> bool:
        """Validate OpenAI API key"""
        try:
            import openai
            client = openai.OpenAI(api_key=api_key)
            # Try a simple API call
            response = client.models.list()
            return True
        except Exception:
            return False
    
    async def _validate_shodan_key(self, api_key: str) -> bool:
        """Validate Shodan API key"""
        try:
            import shodan
            api = shodan.Shodan(api_key)
            api.info()  # Test API call
            return True
        except Exception:
            return False
    
    async def _configure_targets(self) -> bool:
        """Configure target domains/IPs for testing"""
        print("🎯 Target Configuration...")
        print("-" * 40)
        print("Configure targets for penetration testing:")
        print("⚠️  IMPORTANT: Only test targets you own or have explicit permission to test!")
        print()
        
        targets = []
        
        while True:
            target = input("Enter target domain/IP (or 'done' to finish): ").strip()
            
            if target.lower() == 'done':
                break
            
            if not target:
                continue
            
            # Validate target format
            if self._validate_target(target):
                # Ask for scope details
                scope = await self._configure_target_scope(target)
                targets.append({
                    'target': target,
                    'scope': scope
                })
                print(f"✅ Added target: {target}")
            else:
                print("❌ Invalid target format. Please enter a valid domain or IP address.")
            print()
        
        if not targets:
            print("⚠️  No targets configured. You can add them later.")
        
        self.config['targets'] = targets
        return True
    
    def _validate_target(self, target: str) -> bool:
        """Validate target format"""
        # Check if it's an IP address
        ip_pattern = r'^(?:(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)\.){3}(?:25[0-5]|2[0-4][0-9]|[01]?[0-9][0-9]?)$'
        if re.match(ip_pattern, target):
            return True
        
        # Check if it's a domain name
        domain_pattern = r'^(?:[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?\.)*[a-zA-Z0-9](?:[a-zA-Z0-9-]{0,61}[a-zA-Z0-9])?$'
        if re.match(domain_pattern, target):
            return True
        
        return False
    
    async def _configure_target_scope(self, target: str) -> Dict:
        """Configure scope for a specific target"""
        print(f"Configuring scope for {target}:")
        
        scope = {
            'subdomain_enum': True,
            'port_scan': True,
            'web_scan': True,
            'api_scan': True,
            'ssl_scan': True
        }
        
        # Ask for specific configurations
        questions = [
            ('subdomain_enum', 'Enable subdomain enumeration?'),
            ('port_scan', 'Enable port scanning?'),
            ('web_scan', 'Enable web application scanning?'),
            ('api_scan', 'Enable API endpoint scanning?'),
            ('ssl_scan', 'Enable SSL/TLS analysis?')
        ]
        
        for key, question in questions:
            answer = input(f"  {question} (Y/n): ").lower().strip()
            scope[key] = answer != 'n'
        
        return scope
    
    async def _configure_advanced_settings(self) -> bool:
        """Configure advanced settings"""
        print("⚙️  Advanced Settings...")
        print("-" * 40)
        
        settings = {}
        
        # Thread/Concurrency settings
        max_threads = input("Maximum concurrent threads (default: 10): ").strip()
        settings['max_threads'] = int(max_threads) if max_threads.isdigit() else 10
        
        # Timeout settings
        timeout = input("Request timeout in seconds (default: 30): ").strip()
        settings['timeout'] = int(timeout) if timeout.isdigit() else 30
        
        # Rate limiting
        rate_limit = input("Rate limit (requests per second, default: 5): ").strip()
        settings['rate_limit'] = int(rate_limit) if rate_limit.isdigit() else 5
        
        # User agent
        user_agent = input("Custom User-Agent (press Enter for default): ").strip()
        settings['user_agent'] = user_agent if user_agent else "DIVYASTRA/1.0"
        
        # Output settings
        output_format = input("Output format (json/html/both, default: both): ").lower().strip()
        settings['output_format'] = output_format if output_format in ['json', 'html', 'both'] else 'both'
        
        # Stealth mode
        stealth = input("Enable stealth mode? (y/N): ").lower().strip()
        settings['stealth_mode'] = stealth == 'y'
        
        self.config['settings'] = settings
        print("✅ Advanced settings configured")
        print()
        return True
    
    async def _verify_complete_setup(self) -> bool:
        """Verify complete setup configuration"""
        print("🔍 Verifying Complete Setup...")
        print("-" * 40)
        
        # Test network connectivity
        try:
            import httpx
            async with httpx.AsyncClient(timeout=10) as client:
                response = await client.get("https://httpbin.org/get")
                if response.status_code == 200:
                    print("✅ Network connectivity verified")
                else:
                    print("⚠️  Network connectivity issues detected")
        except Exception as e:
            print(f"⚠️  Network test failed: {str(e)}")
        
        # Test Playwright
        try:
            from playwright.async_api import async_playwright
            async with async_playwright() as p:
                browser = await p.chromium.launch(headless=True)
                await browser.close()
            print("✅ Playwright browser automation verified")
        except Exception as e:
            print(f"⚠️  Playwright test failed: {str(e)}")
        
        # Test AI functionality (if API key provided)
        if 'OPENAI_API_KEY' in self.config.get('api_keys', {}):
            try:
                import openai
                client = openai.OpenAI(api_key=self.config['api_keys']['OPENAI_API_KEY'])
                models = client.models.list()
                print("✅ OpenAI API connectivity verified")
            except Exception as e:
                print(f"⚠️  OpenAI API test failed: {str(e)}")
        
        print("✅ Setup verification completed")
        print()
        return True
    
    async def _save_configuration(self) -> bool:
        """Save configuration to file"""
        print("💾 Saving Configuration...")
        print("-" * 40)
        
        try:
            config_file = Path("divyastra_config.json")
            
            # Don't save sensitive API keys to file, keep them in environment
            safe_config = self.config.copy()
            if 'api_keys' in safe_config:
                safe_config['api_keys'] = {k: "***CONFIGURED***" for k in safe_config['api_keys']}
            
            with open(config_file, 'w') as f:
                json.dump(safe_config, f, indent=2)
            
            print(f"✅ Configuration saved to {config_file}")
            
            # Create environment file
            env_file = Path(".env")
            with open(env_file, 'w') as f:
                f.write("# DIVYASTRA Environment Variables\n")
                for key, value in self.config.get('api_keys', {}).items():
                    f.write(f"{key}={value}\n")
            
            print(f"✅ Environment variables saved to {env_file}")
            print()
            return True
            
        except Exception as e:
            print(f"❌ Failed to save configuration: {str(e)}")
            return False
    
    def _display_setup_summary(self):
        """Display setup completion summary"""
        print("🎉 DIVYASTRA Setup Complete!")
        print("=" * 80)
        print()
        print("📋 Setup Summary:")
        print(f"  • Targets configured: {len(self.config.get('targets', []))}")
        print(f"  • API keys configured: {len(self.config.get('api_keys', {}))}")
        print(f"  • External tools available: {sum(self.config.get('available_tools', {}).values())}")
        print()
        print("🚀 Ready to launch DIVYASTRA!")
        print()
        print("Next steps:")
        print("  1. Run: python demo.py")
        print("  2. Or use programmatically with your configured targets")
        print()
        print("⚠️  Remember: Only test targets you own or have explicit permission to test!")
        print("=" * 80)

# Integration function for main application
async def ensure_setup_complete() -> bool:
    """Ensure setup is complete before running DIVYASTRA"""
    config_file = Path("divyastra_config.json")
    
    if not config_file.exists():
        print("🔧 DIVYASTRA not configured. Running setup...")
        setup = DivyastraSetup()
        return await setup.run_complete_setup()
    
    # Load existing configuration
    try:
        with open(config_file, 'r') as f:
            config = json.load(f)
        
        print("✅ DIVYASTRA configuration found")
        
        # Quick verification
        if not config.get('targets'):
            print("⚠️  No targets configured. You may want to run setup again.")
        
        return True
        
    except Exception as e:
        print(f"❌ Error loading configuration: {str(e)}")
        print("🔧 Running setup...")
        setup = DivyastraSetup()
        return await setup.run_complete_setup()

if __name__ == "__main__":
    setup = DivyastraSetup()
    asyncio.run(setup.run_complete_setup())