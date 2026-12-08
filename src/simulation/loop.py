from src.simulation.persistence import accepted_iteration
from src.simulation.pipeline import run_single_iteration

def run_loop(config, array):    
    print(f"Starting simulation loop with {config.n_iterations} iterations with variable {config.variable} and values sensitivity={config.sensitivity}.")
    for i in range(config.n_iterations):
        print(f"Running iteration {i+1}/{config.n_iterations}")
        result = run_single_iteration(config, array)    
        print(f"Iteration {i+1}/{config.n_iterations} completed")
        accepted_iteration(config, i+1, result)
    return