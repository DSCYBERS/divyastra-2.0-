#!/usr/bin/env python3
"""
DIVYASTRA - Simplified Main Execution
Clean and streamlined entry point for the penetration testing suite
"""

import asyncio
import json
import logging
import os
import sys
from pathlib import Path
from datetime import datetime

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format='%(asctime)s - %(levelname)s - %(message)s'
)
log = logging.getLogger(__name__)

class SimpleDivyastra:
    """Simplified DIVYASTRA execution"""
    
    def __init__(self):
        self.results = {}
        self.targets = []
        
    async def run(self):
        """Main execution flow"""
        print("🚀 DIVYASTRA - AI-Powered Web Penetration Testing")
        print("=" * 60)
        
        # Simple setup check
        if not await self._check_basic_requirements():
            return False
            
        # Get targets
        if not await self._get_targets():
            return False
            
        # Execute testing
        await self._execute_testing()
        
        # Generate results
        await self._generate_results()
        
        return True
    
    async def _check_basic_requirements(self):
        """Basic requirements check"""
        print("🔍 Checking requirements...")
        
        missing = []
        
        # Check essential packages
        try:
            import httpx
            print("✅ httpx")
        except ImportError:
            missing.append("httpx")
            
        try:
            from playwright.async_api import async_playwright
            print("✅ playwright")
        except ImportError:
            missing.append("playwright")
        
        if missing:
            print(f"❌ Missing packages: {', '.join(missing)}")
            print("Run: pip install httpx playwright")
            return False
            
        print("✅ Basic requirements satisfied")
        return True
    
    async def _get_targets(self):
        """Get target from user input"""
        print("\n🎯 Target Configuration")
        print("-" * 30)
        
        while True:
            target = input("Enter target domain/IP: ").strip()
            if target:
                if self._validate_target(target):
                    self.targets.append(target)
                    print(f"✅ Target added: {target}")
                    break
                else:
                    print("❌ Invalid target format")
            else:
                print("❌ Target required")
                
        return True
    
    def _validate_target(self, target):
        """Simple target validation"""
        import re
        # Basic domain/IP validation
        return bool(re.match(r'^[a-zA-Z0-9.-]+$', target))
    
    async def _execute_testing(self):
        """Execute penetration testing"""
        print(f"\n🔍 Starting penetration testing...")
        
        for target in self.targets:
            print(f"\nTesting: {target}")
            
            # Basic web reconnaissance
            web_results = await self._basic_web_recon(target)
            
            # Basic vulnerability scanning
            vuln_results = await self._basic_vuln_scan(target)
            
            self.results[target] = {
                'web_recon': web_results,
                'vulnerabilities': vuln_results,
                'timestamp': datetime.now().isoformat()
            }
    
    async def _basic_web_recon(self, target):
        """Basic web reconnaissance"""
        print(f"  📡 Web reconnaissance...")
        
        results = {
            'target': target,
            'ports': [],
            'headers': {},
            'technologies': []
        }
        
        try:
            import httpx
            
            # Test common ports
            ports_to_test = [80, 443, 8080, 8443]
            for port in ports_to_test:
                if await self._test_port(target, port):
                    results['ports'].append(port)
            
            # Get HTTP headers
            async with httpx.AsyncClient(timeout=10) as client:
                for scheme in ['https', 'http']:
                    try:
                        response = await client.get(f"{scheme}://{target}")
                        if response.status_code < 400:
                            results['headers'] = dict(response.headers)
                            results['status_code'] = response.status_code
                            break
                    except:
                        continue
                        
        except Exception as e:
            log.error(f"Web recon failed: {e}")
            
        print(f"    ✅ Found {len(results['ports'])} open ports")
        return results
    
    async def _test_port(self, target, port):
        """Test if port is open"""
        try:
            import socket
            sock = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            sock.settimeout(3)
            result = sock.connect_ex((target, port))
            sock.close()
            return result == 0
        except:
            return False
    
    async def _basic_vuln_scan(self, target):
        """Basic vulnerability scanning"""
        print(f"  🔍 Vulnerability scanning...")
        
        vulnerabilities = []
        
        try:
            import httpx
            
            # Test common vulnerabilities
            test_urls = [
                f"http://{target}/admin",
                f"http://{target}/wp-admin",
                f"http://{target}/phpmyadmin",
                f"http://{target}/.git/config",
                f"http://{target}/robots.txt",
                f"http://{target}/sitemap.xml"
            ]
            
            async with httpx.AsyncClient(timeout=10) as client:
                for url in test_urls:
                    try:
                        response = await client.get(url)
                        if response.status_code == 200:
                            vulnerabilities.append({
                                'type': 'Information Disclosure',
                                'url': url,
                                'status': response.status_code,
                                'severity': 'LOW'
                            })
                    except:
                        continue
                        
            # Test for common headers
            try:
                response = await client.get(f"http://{target}")
                headers = response.headers
                
                # Security headers check
                security_headers = {
                    'X-Frame-Options': 'Clickjacking protection missing',
                    'X-XSS-Protection': 'XSS protection missing',
                    'X-Content-Type-Options': 'MIME sniffing protection missing',
                    'Strict-Transport-Security': 'HSTS missing',
                    'Content-Security-Policy': 'CSP missing',
                    'X-Content-Security-Policy': 'Legacy CSP missing'
                }
                
                for header, description in security_headers.items():
                    if header not in headers:
                        vulnerabilities.append({
                            'type': 'Missing Security Header',
                            'description': description,
                            'header': header,
                            'severity': 'HIGH' if header in ['Strict-Transport-Security', 'Content-Security-Policy'] else 'MEDIUM',
                            'recommendation': f'Add {header} header to improve security'
                        })
                
                # Check for information disclosure in headers
                sensitive_headers = ['Server', 'X-Powered-By', 'X-AspNet-Version']
                for header in sensitive_headers:
                    if header in headers:
                        vulnerabilities.append({
                            'type': 'Information Disclosure',
                            'description': f'Server information exposed via {header} header',
                            'header': header,
                            'value': headers[header],
                            'severity': 'LOW',
                            'recommendation': f'Remove or obscure {header} header'
                        })
                        
            except:
                pass
                
        except Exception as e:
            log.error(f"Vulnerability scan failed: {e}")
            
        print(f"    ✅ Found {len(vulnerabilities)} potential issues")
        return vulnerabilities
    
    async def _generate_results(self):
        """Generate and save results"""
        print(f"\n📊 Generating results...")
        
        # Create reports directory
        reports_dir = Path("reports")
        reports_dir.mkdir(exist_ok=True)
        
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Save JSON report
        json_file = reports_dir / f"divyastra_results_{timestamp}.json"
        with open(json_file, 'w') as f:
            json.dump(self.results, f, indent=2)
        
        print(f"✅ Results saved to: {json_file}")
        
        # Display summary
        for target, results in self.results.items():
            print(f"\n📋 Summary for {target}:")
            print(f"  • Open ports: {len(results['web_recon']['ports'])}")
            print(f"  • Vulnerabilities: {len(results['vulnerabilities'])}")
            
            # Show critical/high severity issues
            high_severity = [v for v in results['vulnerabilities'] 
                           if v.get('severity') in ['CRITICAL', 'HIGH']]
            if high_severity:
                print(f"  • High severity issues: {len(high_severity)}")

async def main():
    """Main entry point"""
    try:
        divyastra = SimpleDivyastra()
        success = await divyastra.run()
        
        if success:
            print("\n🎉 DIVYASTRA scan completed successfully!")
        else:
            print("\n❌ DIVYASTRA scan failed!")
            
        return success
        
    except KeyboardInterrupt:
        print("\n🛑 Scan interrupted by user")
        return False
    except Exception as e:
        print(f"\n❌ Error: {e}")
        return False

if __name__ == "__main__":
    result = asyncio.run(main())
    sys.exit(0 if result else 1)