# DIVYASTRA Agents - AI-Powered Penetration Testing Agents

This directory contains specialized AI-powered agents for advanced web penetration testing and vulnerability discovery.

## 🤖 Available Agents

### 1. Zero Day Hunter Agent (`zero_day_hunter.py`)
Advanced AI-powered zero-day vulnerability discovery agent that combines static analysis, dynamic testing, and intelligent fuzzing.

**Capabilities:**
- 🔍 AI-powered static code analysis
- 🎭 Dynamic behavioral analysis using headless browsers
- 🎲 Intelligent fuzzing with AI-generated payloads
- 🔍 Pattern mining for novel attack vectors
- 🎯 Zero-day candidate analysis and scoring
- 🧪 Automated PoC (Proof of Concept) synthesis
- 📸 Comprehensive evidence collection

### 2. Web Reconnaissance Agent (`web_recon.py`)
Comprehensive web reconnaissance agent for information gathering and attack surface mapping.

## 🚀 Quick Start

### Prerequisites

1. **Install Required Dependencies:**
```bash
cd c:\Users\sutha\Downloads\dsd\divyastra-main
pip install -r requirements.txt
```

2. **Install Playwright Browsers:**
```bash
playwright install
```

3. **Set Environment Variables:**
```bash
# For AI features (optional but recommended)
set OPENAI_API_KEY=your_openai_api_key_here

# For enhanced reconnaissance (optional)
set SHODAN_API_KEY=your_shodan_api_key
set CENSYS_API_ID=your_censys_api_id
set CENSYS_API_SECRET=your_censys_api_secret
```

### Running Agents

#### Option 1: Standalone Execution (Testing)
```bash
# Navigate to the main project directory
cd c:\Users\sutha\Downloads\dsd\divyastra-main

# Run zero day hunter agent (requires proper imports)
python -m agents.zero_day_hunter

# Note: Agents are designed to be used within the main DIVYASTRA framework
```

#### Option 2: Through Main Framework (Recommended)
```bash
# Run the main DIVYASTRA demo
python demo.py

# Or use the framework programmatically
python -c "
from agents.zero_day_hunter import ZeroDayHunterAgent
from core.event_bus import EventBus
from core.scope import Scope

# Initialize components
bus = EventBus()
scope = Scope(target='example.com')
agent = ZeroDayHunterAgent(bus, scope, budget=100)

# Execute agent
import asyncio
asyncio.run(agent.execute())
"
```

## 🔧 Configuration

### Zero Day Hunter Agent Configuration

**Budget System:**
- Each agent operation consumes budget points
- Static Analysis: 2 points
- Dynamic Analysis: 3 points  
- Fuzzing: 4 points
- Pattern Mining: 1 point
- Zero-day Analysis: 1 point
- PoC Generation: Variable (based on candidates)

**AI Features:**
- Requires OpenAI API key for advanced analysis
- Falls back to rule-based analysis without API key
- Supports GPT-4 for optimal results

### Environment Variables

| Variable | Purpose | Required |
|----------|---------|----------|
| `OPENAI_API_KEY` | AI-powered analysis and payload generation | Optional |
| `SHODAN_API_KEY` | Enhanced reconnaissance | Optional |
| `CENSYS_API_ID` | Certificate transparency data | Optional |
| `CENSYS_API_SECRET` | Certificate transparency data | Optional |

## 📁 Output and Evidence

### Evidence Directory Structure
```
evidence/
├── [target]_[timestamp]/
│   ├── [target]_zero_day_evidence.json    # Main results
│   ├── poc_[id].py                        # Generated PoCs
│   └── ...
└── [target]_zero_day_evidence.zip         # Packaged evidence
```

### Result Structure
```json
{
  "target": "example.com",
  "static_analysis": [...],
  "dynamic_analysis": [...],
  "fuzzing_results": [...],
  "zero_day_candidates": [...],
  "pocs": [...],
  "evidence": [...],
  "ai_calls_used": 15,
  "timestamp": 1640995200
}
```

## 🛡️ Security Considerations

### Safe Operation
- All PoCs are designed to be non-destructive
- Dangerous operations are automatically sanitized
- Timeout limits prevent infinite loops
- Sandboxed execution environment for PoC validation

### Ethical Usage
- Only test targets you own or have explicit permission to test
- Respect rate limits and server resources
- Follow responsible disclosure for any findings
- Comply with local laws and regulations

## 🔍 Troubleshooting

### Common Issues

**1. Module Import Errors:**
```bash
# Ensure you're running from the project root
cd c:\Users\sutha\Downloads\dsd\divyastra-main
python -m agents.zero_day_hunter
```

**2. Missing Dependencies:**
```bash
pip install httpx playwright openai
playwright install
```

**3. Browser Launch Failures:**
```bash
# Install system dependencies for Playwright
playwright install-deps
```

**4. Permission Errors:**
```bash
# Run with appropriate permissions
# Ensure evidence directory is writable
```

### Debug Mode
```python
import logging
logging.basicConfig(level=logging.DEBUG)
```

## 📚 API Reference

### ZeroDayHunterAgent Class

```python
class ZeroDayHunterAgent(Agent):
    def __init__(self, bus: EventBus, scope: Scope, budget: int)
    async def execute(self) -> None
    def get_results(self) -> Dict[str, Any]
```

### Key Methods
- `_static_code_analysis()`: Analyzes source code for vulnerabilities
- `_dynamic_behavioral_analysis()`: Browser-based dynamic testing
- `_intelligent_fuzzing()`: AI-powered fuzzing campaign
- `_analyze_zero_day_candidates()`: Identifies potential zero-days
- `_synthesize_pocs()`: Generates exploit proof-of-concepts

## 🤝 Contributing

### Adding New Agents
1. Inherit from the base `Agent` class
2. Implement required methods (`execute`, `get_results`)
3. Follow the event bus pattern for communication
4. Add comprehensive logging and error handling
5. Update this README with agent documentation

### Testing
```bash
# Run tests for agents
python -m pytest tests/agents/
```

## 📄 License

This project is licensed under the MIT License - see the LICENSE file for details.

## ⚠️ Disclaimer

This tool is for educational and authorized security testing purposes only. Users are responsible for compliance with applicable laws and regulations. The developers assume no liability for misuse or damage caused by this software.

## 🆘 Support

- 📧 Email: support@divyastra.dev
- 🐛 Issues: [GitHub Issues](https://github.com/divyastra/issues)
- 📖 Docs: [Full Documentation](https://docs.divyastra.dev)

---

**Happy Hunting! 🎯**