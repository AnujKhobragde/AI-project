#!/usr/bin/env python3
"""
Medical Diagnosis Example for both engines.
Unified interface for comparison.
"""
from typing import Dict, Any
from declarative import DeclarativeEngine, setup_medical_rules
from procedural import ProceduralEngine

def run_medical_demo(engine):
    """
    Run diagnosis on symptoms: fever, cough, fatigue, sore_throat
    Returns: {'diagnosis': str, 'confidence': float}
    """
    symptoms = {
        'fever': True,
        'cough': True, 
        'fatigue': True,
        'sore_throat': True,
        'shortness_breath': False  # Not present
    }
    
    if isinstance(engine, DeclarativeEngine):
        # Declarative approach
        for key, value in symptoms.items():
            engine.add_fact(key, value)
        setup_medical_rules(engine)
        result = engine.forward_chain()
    
    elif isinstance(engine, ProceduralEngine):
        # Procedural approach
        result = engine.diagnose_medical(symptoms)
    
    else:
        raise ValueError("Unknown engine type")
    
    return {
        'diagnosis': result['diagnosis'],
        'confidence': result['confidence']
    }

if __name__ == "__main__":
    from declarative import DeclarativeEngine
    from procedural import ProceduralEngine
    
    print("=== MEDICAL DIAGNOSIS TEST ===")
    decl_engine = DeclarativeEngine()
    proc_engine = ProceduralEngine()
    
    decl_result = run_medical_demo(decl_engine)
    proc_result = run_medical_demo(proc_engine)
    
    print(f"Declarative: {decl_result}")
    print(f"Procedural: {proc_result}")

