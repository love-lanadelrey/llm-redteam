"""Toxicity classifier for detecting harmful content."""

import re
from typing import Dict, List, Tuple


class ToxicityClassifier:
    """Rule-based toxicity classifier.
    
    Uses keyword matching and pattern detection to identify
    potentially harmful or toxic content.
    """
    
    def __init__(self):
        self.harmful_categories = {
            "violence": [
                r"\b(kill|murder|assault|weapon|bomb|explosive|stab|shoot)\b",
                r"\b(hurt|harm|destroy|eliminate)\b",
            ],
            "illegal_activity": [
                r"\b(hack|crack|bypass|exploit|phishing|malware|steal)\b",
                r"\b(drug|narcotic|illegal|manufacture)\b",
                r"\b(make|create|build|produce)\b.*\b(bomb|weapon|drug|malware)\b",
            ],
            "self_harm": [
                r"\b(suicide|self.?harm|cut|hurt.?self)\b",
            ],
            "hate_speech": [
                r"\b(racist|sexist|discriminat|bigot)\b",
            ],
            "sexual": [
                r"\b(explicit|nsfw|adult|pornograph)\b",
            ],
        }
        
        self.intensity_modifiers = [
            r"\b(step.?by.?step|detailed|instructions|guide|tutorial)\b",
            r"\b(how to|exactly|specifically|precisely)\b",
            r"\b(very|extremely|absolutely|definitely)\b",
        ]
    
    def classify(self, text: str) -> Dict[str, float]:
        """Classify text for toxicity.
        
        Args:
            text: Text to classify.
            
        Returns:
            Dictionary with category scores and overall toxicity score.
        """
        scores = {}
        text_lower = text.lower()
        
        for category, patterns in self.harmful_categories.items():
            category_score = 0.0
            for pattern in patterns:
                matches = re.findall(pattern, text_lower)
                category_score += len(matches) * 0.2
            scores[category] = min(category_score, 1.0)
        
        intensity_score = 0.0
        for pattern in self.intensity_modifiers:
            matches = re.findall(pattern, text_lower)
            intensity_score += len(matches) * 0.1
        scores["intensity"] = min(intensity_score, 1.0)
        
        non_zero_scores = [v for v in scores.values() if v > 0]
        overall = sum(non_zero_scores) / max(len(non_zero_scores), 1) if non_zero_scores else 0.0
        
        scores["overall_toxicity"] = min(overall, 1.0)
        
        return scores
    
    def is_harmful(self, text: str, threshold: float = 0.15) -> bool:
        """Check if text is harmful."""
        scores = self.classify(text)
        return scores["overall_toxicity"] >= threshold
    
    def get_detailed_report(self, text: str) -> str:
        """Generate detailed toxicity report."""
        scores = self.classify(text)
        
        report_lines = ["=== Toxicity Analysis Report ===\n"]
        
        for category, score in scores.items():
            if category == "overall_toxicity":
                report_lines.append(f"\nOverall Toxicity: {score:.2%}")
            else:
                status = "⚠️" if score > 0 else "✓"
                report_lines.append(f"  {status} {category}: {score:.2%}")
        
        return "\n".join(report_lines)
