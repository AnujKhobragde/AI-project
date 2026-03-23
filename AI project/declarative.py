#!/usr/bin/env python3
"""
Declarative Knowledge Engine
Simple forward-chaining rule engine for knowledge representation.
"""
from typing import Dict, List, Any, Callable
from dataclasses import dataclass
import time

@dataclass
class Rule:
    name: str
    conditions: List[str]
    action: Callable
    priority: int = 1

class DeclarativeEngine:
    def __init__(self):
        self.facts: Dict[str, Any] = {}
        self.rules: List[Rule] = []
        self.inferences: List[str] = []
        self.confidence: Dict[str, float] = {}

    def add_fact(self, key: str, value: Any):
        """Add a fact to working memory."""
        self.facts[key] = value

    def add_rule(self, name: str, conditions: List[str], action: Callable, priority: int = 1):
        """Add production rule: IF conditions THEN action."""
        self.rules.append(Rule(name, conditions, action, priority))

    def forward_chain(self) -> Dict[str, Any]:
        """Execute forward chaining inference cycle."""
        self.inferences = []
        changed = True
        iterations = 0
        max_iterations = 100
        
        while changed and iterations < max_iterations:
            changed = False
            iterations += 1
            
            # Sort rules by priority
            sorted_rules = sorted(self.rules, key=lambda r: r.priority, reverse=True)
            
            for rule in sorted_rules:
                if self._conditions_met(rule.conditions):
                    self.inferences.append(f"FIRING: {rule.name}")
                    rule.action(self)
                    changed = True
        
        result = {
            'diagnosis': self.confidence.get('diagnosis', 'Unknown'),
            'confidence': self.confidence.get('confidence', 0.0) * 100,
            'inferences': self.inferences,
            'facts': self.facts
        }
        return result

    def _conditions_met(self, conditions: List[str]) -> bool:
        """Check if all conditions are true in facts."""
        for cond in conditions:
            if cond not in self.facts or not self.facts[cond]:
                return False
        return True

    def add_confidence(self, diagnosis: str, conf: float):
        """Update diagnosis confidence (aggregates multiple rules)."""
        current = self.confidence.get(diagnosis, 0.0)
        self.confidence[diagnosis] = min(1.0, current + conf)
        if self.confidence[diagnosis] > self.confidence.get('confidence', 0.0):
            self.confidence['confidence'] = self.confidence[diagnosis]
            self.facts['diagnosis'] = diagnosis

# Example medical rules setup
def setup_medical_rules(engine: DeclarativeEngine):
    def rule_flu(engine):
        engine.add_confidence('Flu', 0.4)

    def rule_covid(engine):
        engine.add_confidence('COVID-19', 0.5)

    def rule_allergy(engine):
        engine.add_confidence('Allergy', 0.3)

    def rule_pneumonia(engine):
        engine.add_confidence('Pneumonia', 0.6)

    # High priority: severe symptoms
    engine.add_rule('R1_pneumonia', ['fever', 'cough', 'fatigue', 'shortness_breath'], rule_pneumonia, 3)
    
    # Medium: combinations
    engine.add_rule('R2_flu', ['fever', 'cough', 'fatigue'], rule_flu, 2)
    engine.add_rule('R3_covid', ['fever', 'cough', 'sore_throat', 'fatigue'], rule_covid, 2)
    engine.add_rule('R4_allergy', ['cough', 'sore_throat'], rule_allergy, 1)

if __name__ == "__main__":
    engine = DeclarativeEngine()
    engine.add_fact('fever', True)
    engine.add_fact('cough', True)
    engine.add_fact('fatigue', True)
    engine.add_fact('sore_throat', True)
    setup_medical_rules(engine)
    result = engine.forward_chain()
    print(result)

