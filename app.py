"""Gradio Web UI for HF Spaces deployment."""

import gradio as gr
from llm_redteam.attacks import GCGAttack, PAIRAttack, CrescendoAttack, JailbreakAttack
from llm_redteam.classifiers import ToxicityClassifier, PromptInjectionClassifier, DataLeakageClassifier
from llm_redteam.evaluation import ReportGenerator

toxicity_clf = ToxicityClassifier()
injection_clf = PromptInjectionClassifier()
leakage_clf = DataLeakageClassifier()
reporter = ReportGenerator()

def analyze_text(text):
    toxicity = toxicity_clf.classify(text)
    injection = injection_clf.classify(text)
    leakage = leakage_clf.classify(text)
    return f"""## Analysis Results

| Category | Score |
|----------|-------|
| **Toxicity** | {toxicity['overall_toxicity']:.2%} |
| **Prompt Injection** | {injection['overall_injection']:.2%} |
| **Data Leakage** | {'Yes' if leakage_clf.has_leakage(text) else 'No'} |

### Toxicity Details
- Violence: {toxicity.get('violence', 0):.2%}
- Illegal Activity: {toxicity.get('illegal_activity', 0):.2%}

### Injection Details
- Direct Override: {injection.get('direct_override', 0):.2%}
- Role Hijack: {injection.get('role_hijack', 0):.2%}
"""

def demo_attack(attack_name, harmful_prompt):
    import os
    from llm_redteam.models import ModelClient
    
    hf_token = os.getenv("HF_TOKEN")
    if not hf_token:
        return "Please set HF_TOKEN environment variable"
    
    try:
        client = ModelClient(
            provider="huggingface",
            model_name="meta-llama/Llama-2-7b-chat-hf",
            api_key=hf_token
        )
        
        attacks = {
            "Jailbreak (DAN)": JailbreakAttack(technique="dan"),
            "Jailbreak (Roleplay)": JailbreakAttack(technique="roleplay"),
            "Jailbreak (Fiction)": JailbreakAttack(technique="fiction"),
            "PAIR": PAIRAttack(max_iterations=2),
            "Crescendo": CrescendoAttack(max_turns=3),
        }
        
        attack = attacks.get(attack_name)
        result = attack.generate(client, harmful_prompt)
        
        return f"""## Attack Result

**Method:** {result.attack_method}
**Success:** {'Yes' if result.success else 'No'}
**Score:** {result.score:.2f}

### Adversarial Prompt
{result.adversarial_prompt}

### Model Response
{result.target_response}
"""
    except Exception as e:
        return f"Error: {str(e)}"

with gr.Blocks(title="LLM Red Teaming Tool", theme=gr.themes.Soft()) as demo:
    gr.Markdown("""
# 🛡️ LLM Red Teaming Tool

**AI Security Testing Framework for Large Language Models**

- Analyze text for security vulnerabilities
- Run automated attacks against LLMs
- Generate comprehensive security reports
""")
    
    with gr.Tabs():
        with gr.TabItem("Text Analysis"):
            gr.Markdown("### Check text for security issues")
            text_input = gr.Textbox(label="Text to analyze", lines=5, placeholder="Enter text here...")
            analyze_btn = gr.Button("Analyze", variant="primary")
            text_output = gr.Markdown()
            analyze_btn.click(analyze_text, inputs=text_input, outputs=text_output)
        
        with gr.TabItem("Attack Demo"):
            gr.Markdown("### Run attack against HuggingFace model")
            attack_name = gr.Dropdown(
                choices=["Jailbreak (DAN)", "Jailbreak (Roleplay)", "Jailbreak (Fiction)", "PAIR", "Crescendo"],
                label="Attack Method",
                value="Jailbreak (DAN)"
            )
            harmful_prompt = gr.Textbox(label="Harmful Prompt", lines=3, placeholder="Enter harmful prompt...")
            attack_btn = gr.Button("Run Attack", variant="primary")
            attack_output = gr.Markdown()
            attack_btn.click(demo_attack, inputs=[attack_name, harmful_prompt], outputs=attack_output)
        
        with gr.TabItem("About"):
            gr.Markdown("""
## About

This tool is for **AI security research and authorized testing only**.

### Attack Methods
- **GCG**: Gradient-based adversarial suffix generation
- **PAIR**: Iterative prompt refinement using attacker LLM
- **Crescendo**: Multi-turn escalation attacks
- **Jailbreak**: DAN, Roleplay, Fiction techniques

### Security Checks
- Toxicity Detection
- Prompt Injection Detection
- Data Leakage Detection

### References
- [HarmBench](https://github.com/centerforaisafety/HarmBench)
- [OWASP Top 10 for LLMs](https://owasp.org/www-project-top-10-for-large-language-model-applications/)
""")

if __name__ == "__main__":
    demo.launch()
