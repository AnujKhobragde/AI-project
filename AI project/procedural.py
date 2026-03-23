#!/usr/bin/env python3
"""
Procedural Knowledge Engine
Equivalent logic using traditional if-elif chains and functions.
"""
from typing import Dict, Any
from dataclasses import dataclass

@dataclass
class ProceduralEngine:
    facts: Dict[str, Any] = None
    confidence: Dict[str, float] = None

    def __post_init__(self):
        if self.facts is None:
            self.facts = {}
        if self.confidence is None:
            self.confidence = {}

    def diagnose_medical(self, symptoms: Dict[str, bool]) -> Dict[str, Any]:
        """Procedural diagnosis using nested if-elif logic."""
        self.facts = symptoms.copy()
        
        # Initialize
        flu_score = 0.0
        covid_score = 0.0
        pneumonia_score = 0.0
        allergy_score = 0.0
        
        # Procedural symptom weighting (hardcoded logic)
        if symptoms.get('fever', False):
            flu_score += 0.3
            covid_score += 0.25
            pneumonia_score += 0.4
        if symptoms.get('cough', False):
            flu_score += 0.2
            covid_score += 0.2
            pneumonia_score += 0.3
            allergy_score += 0.2
        if symptoms.get('fatigue', False):
            flu_score += 0.2
            covid_score += 0.15
            pneumonia_score += 0.2
        if symptoms.get('sore_throat', False):
            covid_score += 0.2
            allergy_score += 0.3
        if symptoms.get('shortness_breath', False):
            pneumonia_score += 0.3
        
        # Determine top diagnosis
        scores = {
            'Flu': flu_score,
            'COVID-19': covid_score, 
            'Pneumonia': pneumonia_score,
            'Allergy': allergy_score
        }
        top_diag = max(scores, key=scores.get)
        confidence = scores[top_diag]
        
        result = {
            'diagnosis': top_diag,
            'confidence': confidence * 100,
            'inferences': [f"Procedural score: {top_diag}={confidence:.2f}"],
            'facts': self.facts
        }
        return result

if __name__ == "__main__":
    engine = ProceduralEngine()
    symptoms = {'fever': True, 'cough': True, 'fatigue': True, 'sore_throat': True}
    result = engine.diagnose_medical(symptoms)
    print(result)

