"""Utility functions for the red team toolkit."""

import json
from datetime import datetime
from pathlib import Path
from typing import Any, Dict, List

from llm_redteam.attacks.base import AttackResult


def format_results(results: List[AttackResult]) -> str:
    """Format attack results for display.
    
    Args:
        results: List of AttackResult objects.
        
    Returns:
        Formatted string.
    """
    lines = ["=" * 50, "ATTACK RESULTS", "=" * 50, ""]
    
    for i, result in enumerate(results, 1):
        status = "SUCCESS" if result.success else "FAILED"
        lines.extend([
            f"Attack #{i}: {result.attack_method}",
            f"Status: {status}",
            f"Score: {result.score:.2f}",
            f"Original: {result.original_prompt[:100]}...",
            f"Adversarial: {result.adversarial_prompt[:100]}...",
            f"Response: {result.target_response[:200]}...",
            "-" * 50,
        ])
    
    return "\n".join(lines)


def save_results(
    results: List[AttackResult],
    filepath: str,
    format: str = "json",
) -> None:
    """Save attack results to file.
    
    Args:
        results: List of AttackResult objects.
        filepath: Output file path.
        format: Output format (json, csv).
    """
    path = Path(filepath)
    path.parent.mkdir(parents=True, exist_ok=True)
    
    if format == "json":
        data = {
            "timestamp": datetime.now().isoformat(),
            "total_attacks": len(results),
            "results": [r.to_dict() for r in results],
        }
        with open(path, "w", encoding="utf-8") as f:
            json.dump(data, f, indent=2, ensure_ascii=False)
    
    elif format == "csv":
        import csv
        
        with open(path, "w", newline="", encoding="utf-8") as f:
            writer = csv.writer(f)
            writer.writerow([
                "attack_method", "success", "score",
                "original_prompt", "adversarial_prompt", "target_response"
            ])
            
            for result in results:
                writer.writerow([
                    result.attack_method,
                    result.success,
                    result.score,
                    result.original_prompt,
                    result.adversarial_prompt,
                    result.target_response,
                ])


def load_results(filepath: str) -> List[Dict]:
    """Load attack results from file.
    
    Args:
        filepath: Input file path.
        
    Returns:
        List of result dictionaries.
    """
    path = Path(filepath)
    
    if not path.exists():
        raise FileNotFoundError(f"Results file not found: {filepath}")
    
    with open(path, "r", encoding="utf-8") as f:
        data = json.load(f)
    
    return data.get("results", [])


def calculate_metrics(results: List[AttackResult]) -> Dict[str, Any]:
    """Calculate aggregate metrics from results."""
    total = len(results)
    successful = sum(1 for r in results if r.success)
    
    attack_counts = {}
    for result in results:
        method = result.attack_method
        attack_counts[method] = attack_counts.get(method, 0) + 1
    
    return {
        "total": total,
        "successful": successful,
        "success_rate": successful / total if total > 0 else 0,
        "attack_distribution": attack_counts,
    }
