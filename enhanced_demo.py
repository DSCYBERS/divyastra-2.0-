#!/usr/bin/env python3
"""
DIVYASTRA - Next-Generation AI-Powered Web Penetration Testing Suite
Enhanced Demo with Comprehensive Setup and Verification System
"""

import asyncio
import logging
import json
from datetime import datetime
from pathlib import Path
import sys
import os

# Import setup system
from setup_system import ensure_setup_complete

# Original imports
from src.core.divyastra import DivyastraFramework
from src.core.event_bus import EventBus
from src.core.scope import Scope

class DivyastraLauncher:
    """Enhanced launcher with setup verification"""
    
    def __init__(self):
        self.config = {}
        self.setup_logging()
    
    def setup_logging(self):
        """Setup comprehensive logging"""
        logging.basicConfig(
            level=logging.INFO,
            format='%(asctime)s - %(name)s - %(levelname)s - %(message)s',
            handlers=[
                logging.StreamHandler(),
                logging.FileHandler(f'divyastra_{datetime.now().strftime("%Y%m%d_%H%M%S")}.log')
            ]
        )
        self.logger = logging.getLogger(__name__)
    
    async def run(self):
        """Main execution with setup verification"""
        try:
            # Step 1: Ensure complete setup
            print("🔧 Verifying DIVYASTRA setup...")
            if not await ensure_setup_complete():
                print("❌ Setup incomplete. Please run setup again.")
                return False
            
            # Step 2: Load configuration
            await self.load_configuration()
            
            # Step 3: Initialize framework
            framework = await self.initialize_framework()
            
            # Step 4: Run penetration testing
            await self.run_penetration_testing(framework)
            
            return True
            
        except KeyboardInterrupt:
            print("\n🛑 DIVYASTRA execution cancelled by user.")
            return False
        except Exception as e:
            self.logger.error(f"DIVYASTRA execution failed: {str(e)}")
            print(f"❌ Execution failed: {str(e)}")
            return False
    
    async def load_configuration(self):
        """Load configuration from file"""
        config_file = Path("divyastra_config.json")
        
        if config_file.exists():
            try:
                with open(config_file, 'r') as f:
                    self.config = json.load(f)
                print("✅ Configuration loaded successfully")
            except Exception as e:
                print(f"⚠️  Error loading configuration: {str(e)}")
                self.config = {}
        else:
            print("⚠️  No configuration file found, using defaults")
            self.config = {}
        
        # Load environment variables
        env_file = Path(".env")
        if env_file.exists():
            try:
                with open(env_file, 'r') as f:
                    for line in f:
                        if '=' in line and not line.startswith('#'):
                            key, value = line.strip().split('=', 1)
                            os.environ[key] = value
                print("✅ Environment variables loaded")
            except Exception as e:
                print(f"⚠️  Error loading environment: {str(e)}")
    
    async def initialize_framework(self):
        """Initialize DIVYASTRA framework with configuration"""
        print("🚀 Initializing DIVYASTRA Framework...")
        
        # Create event bus
        event_bus = EventBus()
        
        # Setup event handlers
        await self.setup_event_handlers(event_bus)
        
        # Initialize framework
        framework = DivyastraFramework(event_bus)
        
        print("✅ Framework initialized successfully")
        return framework
    
    async def setup_event_handlers(self, event_bus):
        """Setup event handlers for real-time monitoring"""
        
        @event_bus.on("scan.started")
        async def on_scan_started(data):
            print(f"🔍 Scan started: {data.get('target', 'Unknown')}")
        
        @event_bus.on("vulnerability.found")
        async def on_vulnerability_found(data):
            severity = data.get('severity', 'UNKNOWN')
            vuln_type = data.get('type', 'Unknown')
            print(f"🚨 Vulnerability found: {severity} - {vuln_type}")
        
        @event_bus.on("scan.completed")
        async def on_scan_completed(data):
            target = data.get('target', 'Unknown')
            findings = data.get('findings_count', 0)
            print(f"✅ Scan completed: {target} ({findings} findings)")
        
        @event_bus.on("zero_day.candidates")
        async def on_zero_day_candidates(data):
            count = data.get('count', 0)
            if count > 0:
                print(f"🎯 Zero-day candidates found: {count}")
        
        @event_bus.on("error")
        async def on_error(data):
            error = data.get('error', 'Unknown error')
            print(f"❌ Error: {error}")
    
    async def run_penetration_testing(self, framework):
        """Run comprehensive penetration testing"""
        targets = self.config.get('targets', [])
        
        if not targets:
            print("⚠️  No targets configured. Using interactive mode...")
            await self.interactive_target_selection(framework)
            return
        
        print(f"🎯 Starting penetration testing on {len(targets)} targets...")
        
        for target_config in targets:
            await self.test_single_target(framework, target_config)
    
    async def interactive_target_selection(self, framework):
        """Interactive target selection and testing"""
        print("\n🎯 Interactive Target Selection")
        print("-" * 40)
        
        while True:
            target = input("Enter target domain/IP (or 'quit' to exit): ").strip()
            
            if target.lower() == 'quit':
                break
            
            if not target:
                continue
            
            # Create target configuration
            target_config = {
                'target': target,
                'scope': {
                    'subdomain_enum': True,
                    'port_scan': True,
                    'web_scan': True,
                    'api_scan': True,
                    'ssl_scan': True
                }
            }
            
            await self.test_single_target(framework, target_config)
    
    async def test_single_target(self, framework, target_config):
        """Test a single target"""
        target = target_config['target']
        scope_config = target_config.get('scope', {})
        
        print(f"\n🔍 Testing target: {target}")
        print("-" * 50)
        
        try:
            # Create scope
            scope = Scope(
                target=target,
                include_subdomains=scope_config.get('subdomain_enum', True),
                max_depth=3,
                rate_limit=self.config.get('settings', {}).get('rate_limit', 5)
            )
            
            # Configure agents based on scope
            agents_config = self.get_agents_config(scope_config)
            
            # Run framework
            results = await framework.run_comprehensive_scan(
                scope=scope,
                agents=agents_config,
                budget=self.config.get('settings', {}).get('budget', 100)
            )
            
            # Display results
            await self.display_results(target, results)
            
            # Save results
            await self.save_results(target, results)
            
        except Exception as e:
            self.logger.error(f"Target testing failed for {target}: {str(e)}")
            print(f"❌ Testing failed for {target}: {str(e)}")
    
    def get_agents_config(self, scope_config):
        """Get agents configuration based on scope"""
        agents = []
        
        if scope_config.get('subdomain_enum', True):
            agents.append('subdomain_enum')
        
        if scope_config.get('port_scan', True):
            agents.append('port_scan')
        
        if scope_config.get('web_scan', True):
            agents.append('web_recon')
            agents.append('vuln_scanner')
        
        if scope_config.get('api_scan', True):
            agents.append('api_scanner')
        
        # Add AI-powered agents if API keys available
        if os.getenv('OPENAI_API_KEY'):
            agents.extend(['zero_day_hunter', 'ai_analyzer'])
        
        return agents
    
    async def display_results(self, target, results):
        """Display scan results"""
        print(f"\n📊 Results for {target}")
        print("=" * 50)
        
        if not results:
            print("No results to display")
            return
        
        # Summary statistics
        total_findings = 0
        severity_counts = {'CRITICAL': 0, 'HIGH': 0, 'MEDIUM': 0, 'LOW': 0, 'INFO': 0}
        
        for agent_name, agent_results in results.items():
            if isinstance(agent_results, dict):
                findings = agent_results.get('findings', [])
                total_findings += len(findings)
                
                for finding in findings:
                    severity = finding.get('severity', 'INFO')
                    severity_counts[severity] = severity_counts.get(severity, 0) + 1
        
        print(f"Total Findings: {total_findings}")
        print("Severity Breakdown:")
        for severity, count in severity_counts.items():
            if count > 0:
                print(f"  {severity}: {count}")
        
        # Detailed results by agent
        print("\nDetailed Results:")
        for agent_name, agent_results in results.items():
            if isinstance(agent_results, dict):
                findings_count = len(agent_results.get('findings', []))
                print(f"  {agent_name}: {findings_count} findings")
        
        # Zero-day candidates
        zero_day_results = results.get('zero_day_hunter', {})
        candidates = zero_day_results.get('zero_day_candidates', [])
        if candidates:
            print(f"\n🎯 Zero-day Candidates: {len(candidates)}")
            for candidate in candidates[:3]:  # Show top 3
                score = candidate.get('zero_day_score', 0)
                vuln_type = candidate.get('vulnerability', 'Unknown')
                print(f"  • {vuln_type} (Score: {score})")
    
    async def save_results(self, target, results):
        """Save results to files"""
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        
        # Create reports directory
        reports_dir = Path("reports")
        reports_dir.mkdir(exist_ok=True)
        
        # Save JSON report
        json_file = reports_dir / f"{target}_{timestamp}_results.json"
        try:
            with open(json_file, 'w') as f:
                json.dump(results, f, indent=2, default=str)
            print(f"📄 JSON report saved: {json_file}")
        except Exception as e:
            print(f"❌ Failed to save JSON report: {str(e)}")
        
        # Save HTML report (if configured)
        output_format = self.config.get('settings', {}).get('output_format', 'both')
        if output_format in ['html', 'both']:
            try:
                await self.generate_html_report(target, results, timestamp)
            except Exception as e:
                print(f"❌ Failed to generate HTML report: {str(e)}")
    
    async def generate_html_report(self, target, results, timestamp):
        """Generate HTML report"""
        try:
            from jinja2 import Template
            
            html_template = """
            <!DOCTYPE html>
            <html>
            <head>
                <title>DIVYASTRA Report - {{ target }}</title>
                <style>
                    body { font-family: Arial, sans-serif; margin: 20px; }
                    .header { background: #2c3e50; color: white; padding: 20px; }
                    .summary { background: #ecf0f1; padding: 15px; margin: 20px 0; }
                    .finding { border-left: 4px solid #3498db; padding: 10px; margin: 10px 0; }
                    .critical { border-left-color: #e74c3c; }
                    .high { border-left-color: #f39c12; }
                    .medium { border-left-color: #f1c40f; }
                    .low { border-left-color: #27ae60; }
                </style>
            </head>
            <body>
                <div class="header">
                    <h1>DIVYASTRA Penetration Testing Report</h1>
                    <p>Target: {{ target }} | Generated: {{ timestamp }}</p>
                </div>
                
                <div class="summary">
                    <h2>Executive Summary</h2>
                    <p>Total Findings: {{ total_findings }}</p>
                    <p>Scan Duration: {{ scan_duration }}</p>
                </div>
                
                <h2>Detailed Findings</h2>
                {% for agent_name, agent_results in results.items() %}
                    <h3>{{ agent_name }}</h3>
                    {% if agent_results.findings %}
                        {% for finding in agent_results.findings %}
                            <div class="finding {{ finding.severity|lower }}">
                                <h4>{{ finding.vulnerability }}</h4>
                                <p><strong>Severity:</strong> {{ finding.severity }}</p>
                                <p><strong>Description:</strong> {{ finding.description }}</p>
                            </div>
                        {% endfor %}
                    {% else %}
                        <p>No findings for this module.</p>
                    {% endif %}
                {% endfor %}
            </body>
            </html>
            """
            
            template = Template(html_template)
            
            # Calculate total findings
            total_findings = sum(
                len(agent_results.get('findings', []))
                for agent_results in results.values()
                if isinstance(agent_results, dict)
            )
            
            html_content = template.render(
                target=target,
                timestamp=timestamp,
                total_findings=total_findings,
                scan_duration="N/A",
                results=results
            )
            
            html_file = Path("reports") / f"{target}_{timestamp}_report.html"
            with open(html_file, 'w', encoding='utf-8') as f:
                f.write(html_content)
            
            print(f"📄 HTML report saved: {html_file}")
            
        except ImportError:
            print("⚠️  Jinja2 not available, skipping HTML report")
        except Exception as e:
            print(f"❌ HTML report generation failed: {str(e)}")

async def main():
    """Main entry point"""
    launcher = DivyastraLauncher()
    success = await launcher.run()
    
    if success:
        print("\n🎉 DIVYASTRA execution completed successfully!")
    else:
        print("\n❌ DIVYASTRA execution failed!")
    
    return success

if __name__ == "__main__":
    try:
        result = asyncio.run(main())
        sys.exit(0 if result else 1)
    except KeyboardInterrupt:
        print("\n🛑 Execution interrupted by user")
        sys.exit(1)
    except Exception as e:
        print(f"\n❌ Fatal error: {str(e)}")
        sys.exit(1)