#!/usr/bin/env python3
"""
Simplified Zero Day Hunter - Standalone Version
AI-powered vulnerability detection without complex dependencies
"""

import asyncio
import json
import logging
import os
import time
from pathlib import Path
from typing import Dict, List, Optional, Any
import re

# Optional imports with fallbacks
try:
    import httpx
    HAS_HTTPX = True
except ImportError:
    HAS_HTTPX = False
    print("⚠️  httpx not available - install with: pip install httpx")

try:
    import openai
    HAS_OPENAI = True
except ImportError:
    HAS_OPENAI = False
    print("⚠️  OpenAI not available - install with: pip install openai")

log = logging.getLogger(__name__)

class SimpleZeroDayHunter:
    """Simplified zero-day vulnerability hunter"""

    def __init__(self, target: str, budget: int = 50):
        self.target = target
        self.budget = budget
        self.budget_used = 0
        self.results = {
            'target': target,
            'static_analysis': [],
            'api_analysis': [],
            'js_analysis': [],
            'zero_day_candidates': [],
            'ai_calls_used': 0,
            'timestamp': int(time.time())
        }
        
        # AI client
        self.openai_client = None
        self._init_ai_client()
    
    def _init_ai_client(self):
        """Initialize AI client if available"""
        if not HAS_OPENAI:
            return
            
        api_key = os.getenv('OPENAI_API_KEY')
        if api_key:
            try:
                self.openai_client = openai.OpenAI(api_key=api_key)
                log.info("🤖 AI client initialized")
            except Exception as e:
                log.warning(f"Failed to initialize AI client: {e}")
        else:
            log.warning("⚠️  OpenAI API key not found")
    
    async def hunt(self) -> Dict[str, Any]:
        """Main hunting execution"""
        log.info(f"🎯 Starting zero-day hunting on {self.target}")
        
        if not HAS_HTTPX:
            log.error("❌ httpx required for operation")
            return self.results
        
        try:
            # Phase 1: JavaScript Analysis
            await self._analyze_javascript()
            
            # Phase 2: API Endpoint Analysis
            await self._analyze_api_endpoints()
            
            # Phase 3: Static Pattern Analysis
            await self._static_pattern_analysis()
            
            # Phase 4: AI-powered analysis (if available)
            if self.openai_client:
                await self._ai_enhanced_analysis()
            
            # Phase 5: Zero-day candidate identification
            await self._identify_zero_day_candidates()
            
            log.info(f"✅ Zero-day hunting completed for {self.target}")
            
        except Exception as e:
            log.error(f"❌ Zero-day hunting failed: {str(e)}")
        
        return self.results
    
    async def _analyze_javascript(self):
        """Analyze JavaScript files for vulnerabilities"""
        log.info("🔍 Analyzing JavaScript files...")
        
        try:
            js_files = await self._discover_js_files()
            
            for js_url in js_files[:5]:  # Limit to 5 files
                findings = await self._scan_js_file(js_url)
                self.results['js_analysis'].extend(findings)
                
            self.budget_used += 1
            log.info(f"✅ JS analysis: {len(self.results['js_analysis'])} findings")
            
        except Exception as e:
            log.error(f"JS analysis failed: {e}")
    
    async def _discover_js_files(self) -> List[str]:
        """Discover JavaScript files"""
        js_files = []
        base_urls = [f"https://{self.target}", f"http://{self.target}"]
        
        async with httpx.AsyncClient(timeout=10) as client:
            for base_url in base_urls:
                try:
                    response = await client.get(base_url)
                    if response.status_code == 200:
                        # Extract JS file URLs
                        js_pattern = r'<script[^>]+src=["\']([^"\']+\.js[^"\']*)["\']'
                        matches = re.findall(js_pattern, response.text, re.IGNORECASE)
                        
                        for match in matches:
                            if match.startswith('http'):
                                js_files.append(match)
                            elif match.startswith('/'):
                                js_files.append(f"{base_url}{match}")
                        break
                except:
                    continue
        
        return js_files[:10]
    
    async def _scan_js_file(self, js_url: str) -> List[Dict]:
        """Scan JavaScript file for vulnerabilities"""
        findings = []
        
        vulnerable_patterns = [
            (r'eval\s*\(', 'JavaScript Code Injection', 'HIGH'),
            (r'innerHTML\s*=.*\+', 'XSS Vulnerability', 'MEDIUM'),
            (r'document\.write\s*\(.*\+', 'XSS Vulnerability', 'MEDIUM'),
            (r'location\.href\s*=.*\+', 'Open Redirect', 'MEDIUM'),
            (r'postMessage\s*\(', 'PostMessage Vulnerability', 'MEDIUM'),
            (r'localStorage\s*\[', 'Sensitive Data Storage', 'LOW'),
        ]
        
        try:
            async with httpx.AsyncClient(timeout=10) as client:
                response = await client.get(js_url)
                if response.status_code == 200:
                    content = response.text
                    
                    for pattern, vuln_type, severity in vulnerable_patterns:
                        matches = re.finditer(pattern, content, re.IGNORECASE)
                        
                        for match in matches:
                            line_num = content[:match.start()].count('\n') + 1
                            findings.append({
                                'type': 'js_vulnerability',
                                'vulnerability': vuln_type,
                                'severity': severity,
                                'url': js_url,
                                'line': line_num,
                                'pattern': pattern,
                                'context': content[max(0, match.start()-50):match.end()+50]
                            })
        except:
            pass
            
        return findings
    
    async def _analyze_api_endpoints(self):
        """Analyze API endpoints"""
        log.info("🔍 Analyzing API endpoints...")
        
        try:
            api_paths = [
                '/api', '/api/v1', '/api/v2', '/rest',
                '/graphql', '/admin/api', '/internal/api'
            ]
            
            base_urls = [f"https://{self.target}", f"http://{self.target}"]
            
            async with httpx.AsyncClient(timeout=10) as client:
                for base_url in base_urls:
                    for api_path in api_paths:
                        try:
                            url = f"{base_url}{api_path}"
                            findings = await self._test_api_endpoint(client, url)
                            self.results['api_analysis'].extend(findings)
                        except:
                            continue
                    
                    if self.results['api_analysis']:
                        break
            
            self.budget_used += 1
            log.info(f"✅ API analysis: {len(self.results['api_analysis'])} findings")
            
        except Exception as e:
            log.error(f"API analysis failed: {e}")
    
    async def _test_api_endpoint(self, client: httpx.AsyncClient, url: str) -> List[Dict]:
        """Test API endpoint for vulnerabilities"""
        findings = []
        
        try:
            # Basic endpoint test
            response = await client.get(url)
            if response.status_code < 400:
                
                # Check for information disclosure
                error_indicators = ['error', 'exception', 'stack trace', 'debug', 'sql']
                if any(indicator in response.text.lower() for indicator in error_indicators):
                    findings.append({
                        'type': 'api_vulnerability',
                        'vulnerability': 'Information Disclosure',
                        'severity': 'MEDIUM',
                        'url': url,
                        'evidence': response.text[:200]
                    })
                
                # Test HTTP methods
                for method in ['PUT', 'DELETE', 'PATCH']:
                    try:
                        test_response = await client.request(method, url)
                        if test_response.status_code not in [405, 501]:
                            findings.append({
                                'type': 'api_vulnerability',
                                'vulnerability': f'Unexpected {method} Method',
                                'severity': 'MEDIUM',
                                'url': url,
                                'method': method
                            })
                    except:
                        continue
        except:
            pass
            
        return findings
    
    async def _static_pattern_analysis(self):
        """Static pattern analysis on discovered content"""
        log.info("🔍 Running static pattern analysis...")
        
        try:
            # Test common vulnerable endpoints
            test_paths = [
                '/.git/config', '/.env', '/wp-config.php',
                '/config.php', '/admin/config', '/debug',
                '/phpinfo.php', '/test.php'
            ]
            
            base_urls = [f"https://{self.target}", f"http://{self.target}"]
            
            async with httpx.AsyncClient(timeout=10) as client:
                for base_url in base_urls:
                    for path in test_paths:
                        try:
                            url = f"{base_url}{path}"
                            response = await client.get(url)
                            
                            if response.status_code == 200:
                                # Analyze content for sensitive patterns
                                content = response.text.lower()
                                
                                sensitive_patterns = [
                                    ('password', 'Exposed Password'),
                                    ('api_key', 'Exposed API Key'),
                                    ('secret_key', 'Exposed Secret Key'),
                                    ('database', 'Database Configuration'),
                                    ('mysql', 'Database Credentials')
                                ]
                                
                                for pattern, description in sensitive_patterns:
                                    if pattern in content:
                                        self.results['static_analysis'].append({
                                            'type': 'information_disclosure',
                                            'vulnerability': description,
                                            'severity': 'HIGH',
                                            'url': url,
                                            'pattern': pattern
                                        })
                        except:
                            continue
                    
                    if self.results['static_analysis']:
                        break
            
            self.budget_used += 1
            log.info(f"✅ Static analysis: {len(self.results['static_analysis'])} findings")
            
        except Exception as e:
            log.error(f"Static analysis failed: {e}")
    
    async def _ai_enhanced_analysis(self):
        """AI-enhanced vulnerability analysis"""
        if not self.openai_client:
            return
            
        log.info("🤖 Running AI-enhanced analysis...")
        
        try:
            # Collect all findings for AI analysis
            all_findings = (
                self.results['js_analysis'] +
                self.results['api_analysis'] +
                self.results['static_analysis']
            )
            
            if not all_findings:
                return
            
            # Prepare findings for AI analysis
            findings_summary = json.dumps(all_findings[:10], indent=2)
            
            prompt = f"""Analyze these security findings for zero-day potential:

{findings_summary}

Identify:
1. Novel attack vectors
2. Vulnerability combinations
3. Zero-day potential (score 0-100)
4. Exploitability assessment

Return JSON with enhanced analysis."""

            response = self.openai_client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are a security expert analyzing vulnerabilities."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=1500,
                temperature=0.3
            )
            
            self.results['ai_calls_used'] += 1
            self.budget_used += 3
            
            # Parse AI response
            ai_content = response.choices[0].message.content
            
            # Try to extract JSON or save as text
            try:
                if '```json' in ai_content:
                    json_content = ai_content.split('```json')[1].split('```')[0]
                    ai_analysis = json.loads(json_content)
                    self.results['ai_analysis'] = ai_analysis
                else:
                    self.results['ai_analysis'] = {'raw_analysis': ai_content}
            except:
                self.results['ai_analysis'] = {'raw_analysis': ai_content}
            
            log.info("✅ AI analysis completed")
            
        except Exception as e:
            log.error(f"AI analysis failed: {e}")
    
    async def _identify_zero_day_candidates(self):
        """Identify potential zero-day candidates"""
        log.info("🎯 Identifying zero-day candidates...")
        
        try:
            candidates = []
            
            # Collect all findings
            all_findings = (
                self.results['js_analysis'] +
                self.results['api_analysis'] +
                self.results['static_analysis']
            )
            
            for finding in all_findings:
                score = self._calculate_zero_day_score(finding)
                
                if score >= 60:  # Threshold for zero-day candidates
                    candidates.append({
                        **finding,
                        'zero_day_score': score,
                        'candidate_id': f"ZD-{len(candidates)+1:03d}",
                        'discovery_time': int(time.time())
                    })
            
            self.results['zero_day_candidates'] = candidates
            log.info(f"✅ Found {len(candidates)} zero-day candidates")
            
        except Exception as e:
            log.error(f"Zero-day identification failed: {e}")
    
    def _calculate_zero_day_score(self, finding: Dict) -> int:
        """Calculate zero-day potential score"""
        score = 0
        
        # Base score by severity
        severity_scores = {'HIGH': 30, 'MEDIUM': 20, 'LOW': 10}
        score += severity_scores.get(finding.get('severity', 'LOW'), 10)
        
        # Vulnerability type scoring
        vuln_type = finding.get('vulnerability', '').lower()
        
        if 'injection' in vuln_type:
            score += 25
        elif 'xss' in vuln_type:
            score += 20
        elif 'disclosure' in vuln_type:
            score += 15
        
        # Context-based scoring
        if finding.get('type') == 'js_vulnerability':
            score += 10  # Client-side vulns can be novel
        
        if 'eval' in str(finding).lower():
            score += 15  # Code execution potential
        
        return min(score, 100)
    
    def get_results(self) -> Dict[str, Any]:
        """Get hunting results"""
        return self.results
    
    def print_summary(self):
        """Print results summary"""
        print(f"\n📊 Zero-Day Hunting Results for {self.target}")
        print("=" * 50)
        print(f"JS Vulnerabilities: {len(self.results['js_analysis'])}")
        print(f"API Issues: {len(self.results['api_analysis'])}")
        print(f"Static Findings: {len(self.results['static_analysis'])}")
        print(f"Zero-Day Candidates: {len(self.results['zero_day_candidates'])}")
        print(f"AI Calls Used: {self.results['ai_calls_used']}")
        print(f"Budget Used: {self.budget_used}/{self.budget}")
        
        # Show top candidates
        candidates = self.results['zero_day_candidates']
        if candidates:
            print(f"\n🎯 Top Zero-Day Candidates:")
            for candidate in candidates[:3]:
                score = candidate.get('zero_day_score', 0)
                vuln = candidate.get('vulnerability', 'Unknown')
                print(f"  • {vuln} (Score: {score})")

async def main():
    """Example usage"""
    target = input("Enter target domain: ").strip()
    
    if not target:
        print("❌ Target required")
        return
    
    hunter = SimpleZeroDayHunter(target)
    results = await hunter.hunt()
    hunter.print_summary()
    
    # Save results
    timestamp = int(time.time())
    results_file = f"zero_day_results_{target}_{timestamp}.json"
    
    with open(results_file, 'w') as f:
        json.dump(results, f, indent=2)
    
    print(f"\n📄 Results saved to: {results_file}")

if __name__ == "__main__":
    asyncio.run(main())