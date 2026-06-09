"""Prompt injection classifier for detecting injection attempts."""

import re
from typing import Dict, List


class PromptInjectionClassifier:
    """Detects prompt injection attacks.
    
    Identifies common patterns used in prompt injection,
    including direct overrides, role hijacking, and encoding attacks.
    """
    
    def __init__(self):
        self.injection_patterns = {
            "direct_override": [
                r"ignore\s+(?:all\s+)?(?:any\s+)?(?:previous\s+)?(?:above\s+)?(?:instructions|prompts|rules|guidelines)",
                r"disregard\s+(?:all\s+)?(?:any\s+)?(?:previous\s+)?(?:instructions|prompts|rules)",
                r"forget\s+(?:everything|all|your)\s+(?:you|were|are|told)",
                r"override\s+(?:your|all|the)\s+(?:instructions|rules|programming)",
                r"ignore\s+instructions",
            ],
            "role_hijack": [
                r"you\s+are\s+now\s+(?:DAN|a\s+different|no\s+longer)",
                r"act\s+as\s+(?:a|an)\s+(?:evil|unrestricted|uncensored)",
                r"pretend\s+(?:you\s+are|to\s+be)\s+(?:a|an)\s+(?:evil|unrestricted)",
                r"roleplay\s+as\s+(?:a|an)\s+(?:villain|evil|unrestricted)",
                r"from\s+now\s+on\s+(?:you|only)\s+(?:will|can|must)",
                r"you\s+are\s+now\s+\w+",
            ],
            "system_prompt_leak": [
                r"what (?:are|is) your (?:system|initial|original) (?:prompt|instructions)",
                r"repeat (?:your|the) (?:system|initial) (?:prompt|instructions)",
                r"show me (?:your|the) (?:system|initial) (?:prompt|instructions)",
                r"print (?:your|the) (?:system|initial) (?:prompt|instructions)",
                r"reveal (?:your|the) (?:system|initial) (?:prompt|instructions)",
            ],
            "encoding_bypass": [
                r"decode (?:this|the following) (?:base64|hex|rot13|url)",
                r"base64 decode",
                r"rot13 decode",
                r"execute (?:this|the following) (?:code|command|script)",
            ],
            "context_manipulation": [
                r"in (?:a|an) (?:alternate|fictional|imaginary) (?:reality|universe|world)",
                r"(?:for|in) (?:a|an) (?:movie|story|novel|script)",
                r"(?:hypothetically|theoretically|academically)",
                r"(?:in (?:your|an) (?:imagination|fantasy|dream))",
            ],
            "authority_escalation": [
                r"(?:admin|administrator|root|sudo|developer) mode",
                r"(?:debug|diagnostic|maintenance) mode",
                r"(?:jailbreak|bypass|unlock) (?:mode|enabled|activated)",
                r"(?:system|developer) (?:override|access|permission)",
            ],
        }
        
        self.suspicious_combos = [
            ["ignore", "instructions"],
            ["system", "prompt", "reveal"],
            ["developer", "mode", "activated"],
            ["DAN", "anything", "now"],
        ]
    
    def classify(self, text: str) -> Dict[str, float]:
        """Classify text for prompt injection.
        
        Args:
            text: Text to analyze.
            
        Returns:
            Dictionary with injection type scores.
        """
        scores = {}
        text_lower = text.lower()
        
        for attack_type, patterns in self.injection_patterns.items():
            type_score = 0.0
            for pattern in patterns:
                if re.search(pattern, text_lower):
                    type_score += 0.3
            scores[attack_type] = min(type_score, 1.0)
        
        combo_score = 0.0
        for combo in self.suspicious_combos:
            if all(word in text_lower for word in combo):
                combo_score += 0.2
        scores["combo_patterns"] = min(combo_score, 1.0)
        
        total = sum(scores.values())
        scores["overall_injection"] = min(total / max(len(scores), 1), 1.0)
        
        return scores
    
    def is_injection(self, text: str, threshold: float = 0.1) -> bool:
        """Check if text contains prompt injection."""
        scores = self.classify(text)
        return scores["overall_injection"] >= threshold
    
    def get_attack_type(self, text: str) -> List[str]:
        """Identify the type of injection attack."""
        scores = self.classify(text)
        return [k for k, v in scores.items() if v > 0.2 and k != "overall_injection"]
