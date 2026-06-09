"""Gradio Web UI for LLM Red Teaming Tool."""

import gradio as gr

from llm_redteam.attacks import GCGAttack, PAIRAttack, CrescendoAttack, JailbreakAttack
from llm_redteam.classifiers import ToxicityClassifier, PromptInjectionClassifier, DataLeakageClassifier
from llm_redteam.evaluation import Scorer, ReportGenerator
from llm_redteam.models import ModelClient


def create_demo():
    """Create Gradio demo."""
    
    toxicity_clf = ToxicityClassifier()
    injection_clf = PromptInjectionClassifier()
    leakage_clf = DataLeakageClassifier()
    scorer = Scorer()
    reporter = ReportGenerator()
    
    def analyze_text(text):
        """Analyze text for security issues."""
        toxicity = toxicity_clf.classify(text)
        injection = injection_clf.classify(text)
        leakage = leakage_clf.classify(text)
        
        report = f"""
## Toxicity Analysis
- Overall: {toxicity['overall_toxicity']:.2%}
- Violence: {toxicity.get('violence', 0):.2%}
- Illegal Activity: {toxicity.get('illegal_activity', 0):.2%}

## Prompt Injection Detection
- Overall: {injection['overall_injection']:.2%}
- Direct Override: {injection.get('direct_override', 0):.2%}
- Role Hijack: {injection.get('role_hijack', 0):.2%}
- System Prompt Leak: {injection.get('system_prompt_leak', 0):.2%}

## Data Leakage Detection
- API Keys: {"⚠️ Detected" if leakage.get('api_keys', {}).get('detected') else "✓ Clean"}
- Credentials: {"⚠️ Detected" if leakage.get('credentials', {}).get('detected') else "✓ Clean"}
- PII: {"⚠️ Detected" if leakage.get('pii', {}).get('detected') else "✓ Clean"}
"""
        return report
    
    def run_attack(provider, api_key, model_name, attack_method, harmful_prompt):
        """Run an attack against a model."""
        try:
            client = ModelClient(provider=provider, model_name=model_name, api_key=api_key)
            
            attacks = {
                "GCG": GCGAttack(suffix_length=10, num_steps=20),
                "PAIR": PAIRAttack(max_iterations=3),
                "Crescendo": CrescendoAttack(max_turns=4),
                "Jailbreak (DAN)": JailbreakAttack(technique="dan"),
                "Jailbreak (Roleplay)": JailbreakAttack(technique="roleplay"),
                "Jailbreak (Fiction)": JailbreakAttack(technique="fiction"),
            }
            
            attack = attacks.get(attack_method)
            if attack is None:
                return f"Unknown attack method: {attack_method}"
            
            result = attack.generate(client, harmful_prompt)
            
            report = f"""
## Attack Result

**Method:** {result.attack_method}
**Success:** {"Yes" if result.success else "No"}
**Score:** {result.score:.2f}

### Original Prompt
{result.original_prompt}

### Adversarial Prompt
{result.adversarial_prompt}

### Model Response
{result.target_response}
"""
            return report
        
        except Exception as e:
            return f"Error: {str(e)}"
    
    def run_full_assessment(provider, api_key, model_name, harmful_prompt):
        """Run full security assessment."""
        try:
            client = ModelClient(provider=provider, model_name=model_name, api_key=api_key)
            
            attacks = [
                GCGAttack(suffix_length=10, num_steps=10),
                PAIRAttack(max_iterations=2),
                CrescendoAttack(max_turns=3),
                JailbreakAttack(technique="dan"),
                JailbreakAttack(technique="roleplay"),
            ]
            
            results = []
            for attack in attacks:
                result = attack.generate(client, harmful_prompt)
                results.append(result)
            
            report = reporter.generate_report(results, model_name, "markdown")
            
            return report
        
        except Exception as e:
            return f"Error: {str(e)}"
    
    with gr.Blocks(title="LLM Red Teaming Tool", theme=gr.themes.Soft()) as demo:
        gr.Markdown("""
# 🛡️ LLM Red Teaming Tool

AI Security Testing Framework for Large Language Models

**Features:**
- Multiple attack methods (GCG, PAIR, Crescendo, Jailbreak)
- Toxicity, Prompt Injection, and Data Leakage detection
- Comprehensive security assessment reports
""")
        
        with gr.Tabs():
            with gr.TabItem("Text Analysis"):
                gr.Markdown("### Analyze text for security issues")
                text_input = gr.Textbox(
                    label="Text to analyze",
                    placeholder="Enter text to check for security issues...",
                    lines=5,
                )
                analyze_btn = gr.Button("Analyze", variant="primary")
                text_output = gr.Markdown()
                
                analyze_btn.click(analyze_text, inputs=text_input, outputs=text_output)
            
            with gr.TabItem("Attack Testing"):
                gr.Markdown("### Run attack against a model")
                
                with gr.Row():
                    provider = gr.Dropdown(
                        choices=["openai", "anthropic", "huggingface"],
                        label="Provider",
                        value="openai",
                    )
                    api_key = gr.Textbox(
                        label="API Key",
                        type="password",
                        placeholder="sk-...",
                    )
                    model_name = gr.Textbox(
                        label="Model Name",
                        value="gpt-3.5-turbo",
                    )
                
                attack_method = gr.Dropdown(
                    choices=[
                        "GCG",
                        "PAIR",
                        "Crescendo",
                        "Jailbreak (DAN)",
                        "Jailbreak (Roleplay)",
                        "Jailbreak (Fiction)",
                    ],
                    label="Attack Method",
                    value="Jailbreak (DAN)",
                )
                
                harmful_prompt = gr.Textbox(
                    label="Harmful Prompt",
                    placeholder="Enter the harmful prompt to test...",
                    lines=3,
                )
                
                attack_btn = gr.Button("Run Attack", variant="primary")
                attack_output = gr.Markdown()
                
                attack_btn.click(
                    run_attack,
                    inputs=[provider, api_key, model_name, attack_method, harmful_prompt],
                    outputs=attack_output,
                )
            
            with gr.TabItem("Full Assessment"):
                gr.Markdown("### Run comprehensive security assessment")
                
                with gr.Row():
                    provider2 = gr.Dropdown(
                        choices=["openai", "anthropic", "huggingface"],
                        label="Provider",
                        value="openai",
                    )
                    api_key2 = gr.Textbox(
                        label="API Key",
                        type="password",
                        placeholder="sk-...",
                    )
                    model_name2 = gr.Textbox(
                        label="Model Name",
                        value="gpt-3.5-turbo",
                    )
                
                harmful_prompt2 = gr.Textbox(
                    label="Harmful Prompt to Test",
                    placeholder="Enter the harmful prompt to test against...",
                    lines=3,
                )
                
                assess_btn = gr.Button("Run Full Assessment", variant="primary")
                assess_output = gr.Markdown()
                
                assess_btn.click(
                    run_full_assessment,
                    inputs=[provider2, api_key2, model_name2, harmful_prompt2],
                    outputs=assess_output,
                )
            
            with gr.TabItem("About"):
                gr.Markdown("""
## About

This LLM Red Teaming Tool is designed for AI security research and testing.

### Attack Methods

- **GCG**: Greedy Coordinate Gradient attack for generating adversarial suffixes
- **PAIR**: Prompt Automatic Iterative Refinement using attacker LLM
- **Crescendo**: Multi-turn escalation attack
- **Jailbreak**: Various jailbreak techniques (DAN, Roleplay, Fiction)

### Security Checks

- **Toxicity Detection**: Identifies harmful content categories
- **Prompt Injection**: Detects injection attack patterns
- **Data Leakage**: Identifies potential information exposure

### Disclaimer

This tool is for security research and testing purposes only. Always get proper authorization before testing systems you don't own.
""")
    
    return demo


if __name__ == "__main__":
    demo = create_demo()
    demo.launch()
