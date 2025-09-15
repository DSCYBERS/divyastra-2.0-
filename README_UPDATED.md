# DIVYASTRA - Next-Generation AI-Powered Web Penetration Testing Suite

<div align="center">

![DIVYASTRA Logo](https://img.shields.io/badge/DIVYASTRA-AI%20Powered-blue?style=for-the-badge&logo=security&logoColor=white)
![Python](https://img.shields.io/badge/Python-3.8+-green?style=for-the-badge&logo=python)
![License](https://img.shields.io/badge/License-MIT-red?style=for-the-badge)
![Status](https://img.shields.io/badge/Status-Active-brightgreen?style=for-the-badge)

*🎯 Ethical Penetration Testing • 🤖 AI-Enhanced Analysis • 🛡️ Zero-Day Discovery*

</div>

## 🚀 Overview

DIVYASTRA is a streamlined, AI-powered web penetration testing suite designed for security professionals, researchers, and ethical hackers. It combines traditional vulnerability scanning with cutting-edge AI analysis to identify potential zero-day vulnerabilities and security weaknesses.

### ✨ Key Features

- 🔍 **Comprehensive Web Reconnaissance** - Port scanning, technology detection, header analysis
- 🤖 **AI-Powered Analysis** - OpenAI integration for intelligent vulnerability assessment
- 🎯 **Zero-Day Discovery** - Advanced pattern recognition for novel attack vectors
- 📊 **Detailed Reporting** - JSON and HTML reports with actionable insights
- 🛡️ **Ethical Focus** - Non-destructive testing with safety mechanisms
- ⚡ **Simplified Execution** - Single-command operation with minimal setup

## 🎯 Quick Start

### Prerequisites
- Python 3.8 or higher
- Internet connection for AI features (optional)

### Installation
```bash
# Clone or download the project
cd divyastra-main

# Install dependencies
pip install httpx openai requests beautifulsoup4

# Optional: Set OpenAI API key for AI features
export OPENAI_API_KEY="your-api-key-here"
```

### Basic Usage
```bash
# Run basic vulnerability scanner
python simple_divyastra.py

# Run advanced AI-powered zero-day hunter
python simple_zero_day_hunter.py
```

## 🛠️ Tools Overview

### 1. Basic Scanner (`simple_divyastra.py`)
Perfect for general vulnerability assessment and reconnaissance.

**Features:**
- ✅ Port scanning (80, 443, 8080, 8443)
- ✅ HTTP header analysis
- ✅ Security header validation
- ✅ Directory enumeration
- ✅ Technology fingerprinting
- ✅ Common vulnerability detection

**Example Output:**
```
🚀 DIVYASTRA - AI-Powered Web Penetration Testing
🎯 Target Configuration
Enter target domain/IP: example.com
✅ Target added: example.com

🔍 Starting penetration testing...
  📡 Web reconnaissance...
    ✅ Found 2 open ports
  🔍 Vulnerability scanning...
    ✅ Found 3 potential issues

📋 Summary for example.com:
  • Open ports: 2
  • Vulnerabilities: 3
  • High severity issues: 1
```

### 2. AI Zero-Day Hunter (`simple_zero_day_hunter.py`)
Advanced tool for discovering potential zero-day vulnerabilities using AI analysis.

**Features:**
- 🤖 AI-enhanced vulnerability analysis
- 🔍 JavaScript code analysis
- 🎯 API endpoint security testing
- 📊 Zero-day scoring algorithm
- 🧠 Pattern recognition for novel attacks
- 📈 Exploitability assessment

**Example Output:**
```
🎯 Starting zero-day hunting on example.com
🔍 Analyzing JavaScript files...
🔍 Analyzing API endpoints...
🤖 Running AI-enhanced analysis...
🎯 Identifying zero-day candidates...

📊 Zero-Day Hunting Results for example.com
JS Vulnerabilities: 2
API Issues: 1
Static Findings: 3
Zero-Day Candidates: 1
AI Calls Used: 3

🎯 Top Zero-Day Candidates:
  • XSS Vulnerability (Score: 85)
  • API Information Disclosure (Score: 72)
```

## 📋 Detailed Features

### Web Reconnaissance
- **Port Scanning**: Identifies open ports on target systems
- **HTTP Analysis**: Examines headers, response codes, and server information
- **Technology Detection**: Identifies web frameworks, CMS, and technologies
- **SSL/TLS Analysis**: Evaluates certificate and encryption configuration

### Vulnerability Detection
- **Security Headers**: Checks for missing security headers (HSTS, CSP, etc.)
- **Information Disclosure**: Identifies exposed files and directories
- **Authentication Issues**: Tests for common auth bypasses
- **Input Validation**: Analyzes for injection vulnerabilities

### AI-Enhanced Analysis
- **Pattern Recognition**: Uses AI to identify novel attack patterns
- **Vulnerability Correlation**: Finds relationships between findings
- **Exploitability Assessment**: Evaluates likelihood of successful exploitation
- **Zero-Day Scoring**: Rates findings for potential zero-day characteristics

### JavaScript Analysis
- **Code Injection**: Identifies eval() and similar dangerous functions
- **XSS Vulnerabilities**: Detects DOM-based XSS patterns
- **Sensitive Data**: Finds exposed credentials and API keys
- **Client-Side Logic**: Analyzes authentication and authorization flaws

### API Security Testing
- **Endpoint Discovery**: Identifies API endpoints and documentation
- **Method Testing**: Validates HTTP method security
- **Parameter Analysis**: Tests for injection and validation issues
- **Authentication**: Evaluates API authentication mechanisms

## 📊 Report Generation

### JSON Reports
Structured data output for automation and integration:
```json
{
  "target": "example.com",
  "scan_time": "2023-12-15T14:30:22",
  "vulnerabilities": [
    {
      "type": "Missing Security Header",
      "severity": "MEDIUM",
      "description": "X-Frame-Options header missing",
      "recommendation": "Add X-Frame-Options: DENY"
    }
  ],
  "zero_day_candidates": [
    {
      "vulnerability": "Novel XSS Pattern",
      "score": 85,
      "exploitability": "HIGH"
    }
  ]
}
```

### Summary Statistics
- Total vulnerabilities found
- Severity breakdown (Critical/High/Medium/Low)
- Zero-day candidate count
- Technology stack analysis
- Security posture assessment

## 🔧 Configuration

### Environment Variables
```bash
# Required for AI features
OPENAI_API_KEY=your-openai-api-key

# Optional: Custom timeout settings
DIVYASTRA_TIMEOUT=30

# Optional: Enable debug logging
DIVYASTRA_DEBUG=1
```

### Advanced Configuration
```python
# Custom scanner configuration
scanner = SimpleDivyastra()
scanner.timeout = 30
scanner.max_threads = 5
scanner.user_agent = "DIVYASTRA Scanner"
```

## 🛡️ Security & Ethics

### Ethical Usage Guidelines
- ⚠️ **Only test systems you own or have explicit written permission to test**
- 📋 **Obtain proper authorization before scanning any network or system**
- 🤝 **Follow responsible disclosure practices for any vulnerabilities found**
- 📖 **Comply with all applicable local, state, and federal laws**

### Safety Features
- **Non-Destructive**: All tests are read-only and safe
- **Rate Limiting**: Built-in delays to avoid overwhelming targets
- **Timeout Protection**: Prevents hanging connections
- **Error Handling**: Graceful failure without system impact

### Legal Disclaimer
This tool is intended for educational purposes and authorized security testing only. Users are solely responsible for ensuring they have proper authorization before scanning any systems. The developers assume no liability for misuse or any damages resulting from the use of this software.

## 🔍 Advanced Usage

### Programmatic Integration
```python
import asyncio
from simple_zero_day_hunter import SimpleZeroDayHunter

async def custom_scan(target):
    hunter = SimpleZeroDayHunter(target, budget=100)
    results = await hunter.hunt()
    return results

# Run custom scan
results = asyncio.run(custom_scan("example.com"))
print(f"Found {len(results['zero_day_candidates'])} zero-day candidates")
```

### Batch Scanning
```python
targets = ["site1.com", "site2.com", "site3.com"]

for target in targets:
    hunter = SimpleZeroDayHunter(target)
    results = await hunter.hunt()
    hunter.print_summary()
```

### Custom Analysis
```python
# Custom vulnerability patterns
custom_patterns = [
    (r'admin_token\s*=', 'Exposed Admin Token', 'HIGH'),
    (r'debug\s*=\s*true', 'Debug Mode Enabled', 'MEDIUM')
]

# Add to scanner configuration
hunter.custom_patterns = custom_patterns
```

## 📚 Project Structure

```
divyastra-main/
├── simple_divyastra.py          # Main vulnerability scanner
├── simple_zero_day_hunter.py    # AI-powered zero-day hunter
├── requirements.txt             # Python dependencies
├── cleanup.py                   # Project cleanup utility
├── USAGE.md                     # Quick start guide
├── README.md                    # This comprehensive guide
├── agents/                      # Legacy advanced agents
│   ├── zero_day_hunter.py      # Original complex agent
│   └── README.md               # Agent documentation
└── reports/                     # Generated scan reports
    ├── *.json                  # Structured data reports
    └── *.html                  # Human-readable reports
```

## 🚀 Performance Optimization

### Scanning Speed
- **Concurrent Requests**: Parallel processing for faster scans
- **Smart Timeouts**: Adaptive timeout based on response times
- **Efficient Parsing**: Optimized regex patterns for vulnerability detection
- **Caching**: Results caching to avoid duplicate requests

### Resource Usage
- **Memory Efficient**: Streaming processing for large responses
- **CPU Optimized**: Efficient algorithms for pattern matching
- **Network Friendly**: Respectful request rates and user agents

## 🔧 Troubleshooting

### Common Issues

**Import Errors**
```bash
# Solution: Install missing dependencies
pip install httpx openai requests beautifulsoup4
```

**Network Timeouts**
```bash
# Solution: Increase timeout settings
export DIVYASTRA_TIMEOUT=60
```

**Permission Errors**
```bash
# Solution: Check directory permissions
mkdir -p reports
chmod 755 reports
```

**AI Features Not Working**
```bash
# Solution: Set OpenAI API key
export OPENAI_API_KEY="your-key-here"
# Verify key is valid
python -c "import openai; print('AI features available')"
```

### Debug Mode
```bash
# Enable verbose logging
export DIVYASTRA_DEBUG=1
python simple_divyastra.py
```

### Performance Tuning
```python
# Adjust scanner settings for better performance
scanner.timeout = 10        # Faster timeouts
scanner.max_threads = 10    # More concurrent requests
scanner.delay = 0.1         # Minimal delay between requests
```

## 🤝 Contributing

We welcome contributions to DIVYASTRA! Here's how you can help:

### Development Setup
```bash
git clone <repository-url>
cd divyastra-main
pip install -r requirements.txt
python -m pytest tests/  # Run tests
```

### Contribution Guidelines
1. **Fork the repository** and create a feature branch
2. **Write tests** for new functionality
3. **Follow coding standards** (PEP 8 for Python)
4. **Update documentation** for any new features
5. **Submit a pull request** with detailed description

### Areas for Contribution
- 🔍 New vulnerability detection patterns
- 🤖 Enhanced AI analysis capabilities
- 📊 Improved reporting formats
- 🛡️ Additional security checks
- 🚀 Performance optimizations

## 📈 Roadmap

### Version 2.0 (Upcoming)
- 🌐 **Web Interface**: Browser-based dashboard
- 🔄 **Continuous Monitoring**: Scheduled scans and alerts
- 📱 **Mobile Reports**: Mobile-optimized reporting
- 🔗 **Integration APIs**: REST API for external tools

### Version 2.1 (Future)
- 🤖 **Custom AI Models**: Specialized vulnerability detection models
- 🔍 **Advanced Fuzzing**: Intelligent input generation
- 📊 **Machine Learning**: Anomaly detection and pattern learning
- 🌍 **Multi-Language**: Support for multiple programming languages

## 📞 Support

### Community Support
- 📧 **Email**: [Create an issue for support requests]
- 💬 **Discussions**: [GitHub Discussions for community help]
- 📖 **Documentation**: [Complete documentation and examples]

### Professional Support
For enterprise users and professional support:
- 🏢 **Enterprise Features**: Advanced scanning capabilities
- 🛠️ **Custom Development**: Tailored solutions
- 🎓 **Training**: Security team training and certification

## 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

```
MIT License

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.
```

## 🙏 Acknowledgments

- **Security Community**: For continuous feedback and vulnerability research
- **OpenAI**: For providing AI capabilities for advanced analysis
- **Python Community**: For excellent libraries and frameworks
- **Ethical Hackers**: For responsible disclosure and testing practices

---

<div align="center">

**⚠️ Remember: Only test systems you own or have explicit permission to test ⚠️**

**🎯 Happy Ethical Hacking! 🛡️**

Made with ❤️ by the DIVYASTRA Team

[⭐ Star this project](https://github.com/your-repo/divyastra) | [🐛 Report Issues](https://github.com/your-repo/divyastra/issues) | [📖 Documentation](https://github.com/your-repo/divyastra/wiki)

</div>