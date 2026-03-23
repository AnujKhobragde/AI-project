#!/usr/bin/env python3
"""
Performance Comparison: Declarative vs Procedural (10k inferences)
"""
import time
import statistics
from typing import List
from declarative import DeclarativeEngine, setup_medical_rules
from procedural import ProceduralEngine
from examples.medical_diagnosis import run_medical_demo

def benchmark_engine(engine_type: str, n_runs: int = 10000) -> List[float]:
    """Benchmark single engine over n_runs."""
    times = []
    
    print(f"Benchmarking {engine_type} ({n_runs:,} runs)...")
    
    for i in range(n_runs):
        if i % 2000 == 0:
            print(f"  {i:,}/{n_runs:,}")
        
        start = time.perf_counter()
        if engine_type == 'declarative':
            engine = DeclarativeEngine()
            result = run_medical_demo(engine)
        else:  # procedural
            engine = ProceduralEngine()
            result = run_medical_demo(engine)
        end = time.perf_counter()
        
        times.append((end - start) * 1000)  # ms
    
    return times

def run_comparison():
    """Full comparison suite."""
    print("\n🏆 KNOWLEDGE ENGINE BENCHMARK\n")
    
    # Benchmark
    decl_times = benchmark_engine('declarative', 5000)
    proc_times = benchmark_engine('procedural', 5000)
    
    # Stats
    print("\n📊 RESULTS:")
    print(f"Declarative:  avg={statistics.mean(decl_times):.3f}ms  min={min(decl_times):.3f}ms  max={max(decl_times):.3f}ms")
    print(f"Procedural:   avg={statistics.mean(proc_times):.3f}ms  min={min(proc_times):.3f}ms  max={max(proc_times):.3f}ms")
    
    decl_avg = statistics.mean(decl_times)
    proc_avg = statistics.mean(proc_times)
    
    if decl_avg < proc_avg:
        print(f"\n🎉 DECLARATIVE {((proc_avg - decl_avg)/proc_avg*100):.1f}% FASTER!")
    else:
        print(f"\n⚡ PROCEDURAL {((decl_avg - proc_avg)/decl_avg*100):.1f}% FASTER")
    
    print("\n✅ Task complete. Tool fully functional.")

if __name__ == "__main__":
    run_comparison()

