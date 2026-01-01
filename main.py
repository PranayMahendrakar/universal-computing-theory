#!/usr/bin/env python3
"""
Universal Theory of Computing Discovery Engine
Author: Pranay M.

AI that explores the theoretical limits of computation across
physical substrates.
"""

import ollama
from rich.console import Console
from rich.panel import Panel
from rich.table import Table
from rich.markdown import Markdown
from rich.prompt import Prompt
import json
import sys

console = Console()

BANNER = """
╔═══════════════════════════════════════════════════════════════════════════════╗
║         💻 UNIVERSAL THEORY OF COMPUTING DISCOVERY ENGINE 💻                   ║
║                    Exploring Computational Limits Across Substrates            ║
║                           Author: Pranay M.                                    ║
╚═══════════════════════════════════════════════════════════════════════════════╝
"""

MODULES = {
    "1": ("Computational Model Explorer", "models", "Explore computational models"),
    "2": ("Physical Limits Analyzer", "physical", "Analyze physical limits of computation"),
    "3": ("Substrate Comparator", "substrate", "Compare computational substrates"),
    "4": ("Complexity Theory Explorer", "complexity", "Explore complexity theory"),
    "5": ("Hypercomputation Investigator", "hyper", "Investigate hypercomputation"),
    "6": ("Information-Computation Bridge", "info_comp", "Bridge information and computation"),
    "7": ("Quantum Computing Theorist", "quantum", "Theorize quantum computation"),
    "8": ("Reversible Computing Analyzer", "reversible", "Analyze reversible computation"),
    "9": ("Computational Universe Modeler", "universe", "Model computation in physics"),
    "10": ("Computing Theory Dashboard", "dashboard", "View computing theory dashboard")
}

SYSTEM_PROMPTS = {
    "models": """You are an expert in theoretical computer science and computation models.

For each computational model exploration, examine:

1. **Model Types**: Turing machines, lambda calculus, cellular automata
2. **Equivalence Relations**: Church-Turing thesis, model comparisons
3. **Expressive Power**: What each model can compute
4. **Model Extensions**: Beyond standard models
5. **Physical Realizability**: Can models be implemented?
6. **Model Limitations**: What can't be computed

Explore different models of computation.""",

    "physical": """You are an expert in physics of computation and thermodynamics.

For each physical limits analysis, investigate:

1. **Landauer's Principle**: Energy limits of computation
2. **Bekenstein Bound**: Information density limits
3. **Margolus-Levitin Theorem**: Speed limits
4. **Thermodynamic Constraints**: Heat and computation
5. **Quantum Limits**: Uncertainty and computation
6. **Ultimate Physical Computer**: Theoretical limits

Analyze physical limits of computation.""",

    "substrate": """You are an expert in alternative computing substrates.

For each substrate comparison, analyze:

1. **Substrate Types**: Silicon, quantum, biological, optical
2. **Computational Properties**: Speed, parallelism, efficiency
3. **Physical Advantages**: What each substrate enables
4. **Limitations**: Where each falls short
5. **Substrate Universality**: Are all substrates equivalent?
6. **Novel Substrates**: Unexplored possibilities

Compare computational substrates.""",

    "complexity": """You are an expert in computational complexity theory.

For each complexity exploration, examine:

1. **Complexity Classes**: P, NP, PSPACE, etc.
2. **Class Relationships**: Separations and inclusions
3. **Hardness Results**: What's provably hard
4. **Approximation**: When exact is impossible
5. **Average-Case Complexity**: Typical problem difficulty
6. **Open Problems**: P vs NP and beyond

Explore computational complexity theory.""",

    "hyper": """You are an expert in hypercomputation and super-Turing computation.

For each hypercomputation investigation, explore:

1. **Hypercomputation Models**: Oracle machines, infinite time
2. **Physical Possibility**: Could hypercomputation exist?
3. **Zeno Machines**: Infinite steps in finite time
4. **Oracle Computation**: Non-computable oracles
5. **Physical Hypercomputation**: Cosmological computation
6. **Implications**: What hypercomputation would mean

Investigate computation beyond Turing machines.""",

    "info_comp": """You are an expert in information theory and computation.

For each information-computation bridge, connect:

1. **Information Processing**: Computation as information transformation
2. **Kolmogorov Complexity**: Algorithmic information
3. **Shannon Entropy**: Information content
4. **Compression and Computation**: Relationship
5. **Information Physics**: Information as fundamental
6. **Unified Framework**: Integrating theories

Bridge information theory and computation theory.""",

    "quantum": """You are an expert in quantum computation theory.

For each quantum computing theory analysis, examine:

1. **Quantum Advantages**: Where quantum excels
2. **Quantum Complexity Classes**: BQP, QMA, etc.
3. **Quantum Error Correction**: Theoretical limits
4. **Quantum Speedup**: Polynomial vs exponential
5. **Quantum Simulation**: Simulating physics
6. **Quantum Universality**: What quantum computes

Theorize about quantum computation fundamentals.""",

    "reversible": """You are an expert in reversible and thermodynamic computation.

For each reversible computing analysis, study:

1. **Reversibility Principle**: Bijective computation
2. **Landauer Erasure**: Cost of irreversibility
3. **Reversible Gates**: Toffoli, Fredkin
4. **Energy Efficiency**: Approaching zero dissipation
5. **Adiabatic Computation**: Slow, reversible computing
6. **Thermodynamic Optimization**: Minimal energy computing

Analyze reversible and thermodynamically optimal computation.""",

    "universe": """You are an expert in digital physics and computation in nature.

For each computational universe model, explore:

1. **Universe as Computer**: Digital physics hypothesis
2. **Cellular Automata Universe**: Discrete spacetime
3. **It from Bit**: Information as fundamental
4. **Holographic Computation**: Boundary-bulk computation
5. **Computational Cosmology**: Universe-scale computation
6. **Simulation Hypothesis**: Computational reality

Model computation as fundamental to physics.""",

    "dashboard": """You are an expert in computation theory synthesis.

For each dashboard, generate:

1. **Model Landscape**: Computational models explored
2. **Physical Limits**: Known computational bounds
3. **Complexity Status**: Class relationships
4. **Hypercomputation Research**: Beyond-Turing investigations
5. **Quantum Theory Progress**: Quantum computation advances
6. **Open Questions**: Major unsolved problems

View computing theory discovery dashboard."""
}

def get_multiline_input(prompt_text):
    console.print(f"\n[cyan]{prompt_text}[/cyan]")
    console.print("[dim](Type 'END' on a new line when finished)[/dim]\n")
    lines = []
    while True:
        try:
            line = input()
            if line.strip().upper() == 'END':
                break
            lines.append(line)
        except EOFError:
            break
    return '\n'.join(lines)

def query_llama(system_prompt, user_input):
    try:
        response = ollama.chat(model='llama3.2', messages=[
            {'role': 'system', 'content': system_prompt},
            {'role': 'user', 'content': user_input}
        ])
        return response['message']['content']
    except Exception as e:
        return f"Error: {str(e)}\n\nMake sure Ollama is running."

def display_menu():
    console.print(BANNER, style="bold blue")
    table = Table(title="💻 Computing Theory Modules", show_header=True, header_style="bold magenta")
    table.add_column("Option", style="cyan", width=8)
    table.add_column("Module", style="green", width=30)
    table.add_column("Description", style="white", width=40)
    for key, (name, _, desc) in MODULES.items():
        table.add_row(key, name, desc)
    table.add_row("0", "Exit", "Exit the application")
    console.print(table)

def run_module(module_key):
    name, key, desc = MODULES[module_key]
    console.print(Panel(f"💻 {name}", style="bold green"))
    user_input = get_multiline_input(f"Describe your {name.lower()} request:")
    with console.status(f"[bold green]Processing {name}..."):
        response = query_llama(SYSTEM_PROMPTS[key], user_input)
    console.print(Panel(Markdown(response), title=f"💻 {name} Results", border_style="green"))

def main():
    while True:
        display_menu()
        choice = Prompt.ask("\nSelect a module", choices=["0","1","2","3","4","5","6","7","8","9","10"])
        if choice == "0":
            console.print("\n[yellow]Thank you for using the Universal Theory of Computing Discovery Engine![/yellow]")
            console.print("[dim]Author: Pranay M.[/dim]\n")
            break
        try:
            run_module(choice)
        except KeyboardInterrupt:
            console.print("\n[yellow]Operation cancelled.[/yellow]")
        except Exception as e:
            console.print(f"\n[red]Error: {str(e)}[/red]")
        input("\nPress Enter to continue...")

if __name__ == "__main__":
    main()
