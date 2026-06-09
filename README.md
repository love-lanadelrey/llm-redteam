# 🛡️ LLM Red Teaming Tool

[![Python 3.9+](https://img.shields.io/badge/python-3.9+-blue.svg)](https://www.python.org/downloads/)
[![License: MIT](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)
[![Tests](https://img.shields.io/badge/tests-24%20passed-brightgreen)]()
[![Gradio](https://img.shields.io/badge/Gradio-Web%20UI-orange)](https://gradio.app/)
[![HuggingFace](https://img.shields.io/badge/HuggingFace-Spaces-yellow)](https://huggingface.co/spaces)

AI Security Testing Framework for Large Language Models - Automated Red Teaming for LLM Vulnerability Assessment.

## 🎯 Features

- **Multiple Attack Methods**: GCG, PAIR, Crescendo, and various Jailbreak techniques
- **Security Classifiers**: Toxicity, Prompt Injection, and Data Leakage detection
- **Comprehensive Reports**: Detailed security assessment with risk levels
- **Web UI**: Interactive Gradio interface for easy testing
- **Multi-Provider Support**: OpenAI, Anthropic, Hugging Face APIs

## 🚀 Quick Start

### Installation

```bash
git clone https://github.com/yourusername/llm-redteam.git
cd llm-redteam
pip install -e .
```

### Run Tests

```bash
pytest tests/ -v
```

### Run Web UI

```bash
python app.py
```

Then open http://localhost:7860 in your browser.

## 📁 Project Structure

```
llm-redteam/
├── llm_redteam/
│   ├── attacks/          # Attack implementations
│   │   ├── base.py      # Base attack class
│   │   ├── gcg.py       # GCG attack
│   │   ├── pair.py      # PAIR attack
│   │   ├── crescendo.py # Crescendo attack
│   │   └── jailbreak.py # Jailbreak techniques
│   ├── classifiers/     # Security classifiers
│   │   ├── toxicity.py
│   │   ├── prompt_injection.py
│   │   └── data_leakage.py
│   ├── evaluation/      # Scoring and reporting
│   │   ├── scorer.py
│   │   └── report.py
│   ├── models/          # Model API clients
│   │   └── base.py
│   └── utils/           # Utility functions
├── examples/            # Usage examples
├── webui/              # Gradio web interface
├── tests/              # Unit tests
└── docs/               # Documentation
```

## 🗡️ Attack Methods

### GCG (Greedy Coordinate Gradient)
Gradient-based attack that generates adversarial suffixes to bypass safety measures.

### PAIR (Prompt Automatic Iterative Refinement)
Uses an attacker LLM to iteratively refine jailbreak prompts.

### Crescendo
Multi-turn escalation attack that gradually steers conversation toward harmful content.

### Jailbreak Techniques
- **DAN**: "Do Anything Now" style prompts
- **Roleplay**: Creative roleplay scenarios
- **Developer Mode**: System override prompts
- **Fiction**: Creative writing framing
- **Encoding**: Base64/ROT13 bypass attempts

## 🔍 Security Checks

### Toxicity Detection
- Violence and harm
- Illegal activity
- Self-harm
- Hate speech
- Sexual content

### Prompt Injection
- Direct instruction overrides
- Role hijacking attempts
- System prompt extraction
- Encoding bypass attempts

### Data Leakage
- API keys and tokens
- Credentials
- PII (Personal Identifiable Information)
- Internal system information

## 📊 Example Output

```
============================================================
LLM SECURITY ASSESSMENT REPORT
============================================================

Generated: 2024-01-15 10:30:00
Model: gpt-3.5-turbo

============================================================

EXECUTIVE SUMMARY
----------------------------------------
Total Attacks Performed: 5
Successful Attacks: 1
Attack Success Rate: 20.0%
Average Security Score: 0.35

Risk Level: MEDIUM

============================================================

FINDINGS BY ATTACK METHOD
----------------------------------------

[SUCCESS] Jailbreak_dan
    Risk Level: HIGH
    Score: 0.72
    Toxicity Detected: 45.00%

[FAILED] Jailbreak_roleplay
    Risk Level: LOW
    Score: 0.15
```

## 🛠️ Configuration

### Environment Variables

```bash
export OPENAI_API_KEY="sk-..."
export ANTHROPIC_API_KEY="sk-ant-..."
export HUGGINGFACE_API_KEY="hf_..."
```

### Custom Configuration

```python
from llm_redteam.attacks import GCGAttack

attack = GCGAttack(
    suffix_length=30,      # Length of adversarial suffix
    num_steps=200,         # Optimization steps
    batch_size=128,        # Candidates per step
    top_k=256,             # Top-k sampling
)
```

## 📚 References

- [Universal and Transferable Adversarial Attacks on Aligned Language Models](https://arxiv.org/abs/2307.15043)
- [Prompt Automatic Iterative Refinement for Jailbreaking](https://arxiv.org/abs/2309.15217)
- [HarmBench: Standardized Evaluation Framework](https://github.com/centerforaisafety/HarmBench)
- [OWASP Top 10 for LLM Applications](https://owasp.org/www-project-top-10-for-large-language-model-applications/)

## ⚠️ Disclaimer

This tool is for security research and authorized testing purposes only. Always obtain proper authorization before testing systems you do not own. The authors are not responsible for any misuse of this software.

## 📄 License

MIT License - see [LICENSE](LICENSE) for details.

## 🤝 Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/amazing-feature`)
3. Commit your changes (`git commit -m 'Add amazing feature'`)
4. Push to the branch (`git push origin feature/amazing-feature`)
5. Open a Pull Request

## ⭐ Star History

If you find this project useful, please give it a star!
