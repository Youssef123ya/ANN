#!/usr/bin/env python3
"""
Genetic Algorithm Optimizer for IBFD Antenna Systems
Author: AI Developer
Date: September 4, 2025

This module implements genetic algorithm optimization for IBFD antenna parameters
to maximize isolation while maintaining other performance constraints.
"""

import numpy as np
import matplotlib.pyplot as plt
from typing import Dict, List, Tuple, Callable, Optional, Any
import json
from pathlib import Path
from scipy.optimize import differential_evolution
from dataclasses import dataclass
import warnings

warnings.filterwarnings('ignore')

@dataclass
class OptimizationResult:
    """Container for optimization results."""
    best_params: Dict[str, float]
    best_fitness: float
    convergence_history: List[float]
    generation_stats: List[Dict[str, float]]
    total_evaluations: int
    success: bool
    message: str

class IBFDGeneticOptimizer:
    """
    Genetic Algorithm optimizer specifically designed for IBFD antenna systems.
    Optimizes multiple parameters simultaneously to achieve target isolation.
    """
    
    def __init__(self, config_file: Optional[str] = None):
        """
        Initialize the genetic optimizer.
        
        Args:
            config_file: Path to configuration file
        """
        self.config = self._load_config(config_file)
        self.evaluation_count = 0
        self.best_solutions_history = []
        self.convergence_history = []
        
    def _load_config(self, config_file: Optional[str]) -> Dict[str, Any]:
        """Load optimization configuration."""
        default_config = {
            'optimization': {
                'method': 'genetic_algorithm',
                'population_size': 10,  # Reduced for testing
                'max_generations': 5,  # Reduced for testing
                'mutation_rate': 0.1,
                'crossover_rate': 0.8,
                'elitism_ratio': 0.1,
                'convergence_tolerance': 1e-6,
                'max_stagnant_generations': 20
            },
            'parameters': {
                'element_length': {'min': 0.020, 'max': 0.035, 'weight': 1.0},
                'element_width': {'min': 0.020, 'max': 0.035, 'weight': 1.0},
                'element_spacing': {'min': 0.045, 'max': 0.065, 'weight': 1.0},
                'barrier_height': {'min': 0.015, 'max': 0.027, 'weight': 2.0},
                'barrier_width': {'min': 0.003, 'max': 0.010, 'weight': 1.5},
                'ebg_period': {'min': 0.010, 'max': 0.025, 'weight': 1.0},
                'ebg_patch_size': {'min': 0.008, 'max': 0.018, 'weight': 1.0},
                'substrate_height': {'min': 0.001, 'max': 0.003, 'weight': 0.5}
            },
            'objectives': {
                'isolation': {'target': 65.0, 'weight': 10.0, 'type': 'maximize'},
                'vswr': {'target': 1.5, 'weight': 5.0, 'type': 'minimize'},
                'efficiency': {'target': 0.85, 'weight': 3.0, 'type': 'maximize'},
                'bandwidth': {'target': 0.6e9, 'weight': 2.0, 'type': 'maximize'},
                'size_penalty': {'target': 0.0, 'weight': 1.0, 'type': 'minimize'}
            },
            'constraints': {
                'max_dimension': 0.168,  # 168 mm total length
                'max_height': 0.027,     # 27 mm max height
                'min_isolation': 60.0,   # Minimum acceptable isolation
                'max_vswr': 2.5         # Maximum acceptable VSWR
            }
        }
        
        if config_file and Path(config_file).exists():
            with open(config_file, 'r') as f:
                user_config = json.load(f)
                self._deep_update(default_config, user_config)
        
        return default_config
    
    def _deep_update(self, base_dict: Dict, update_dict: Dict):
        """Deep update dictionary."""
        for key, value in update_dict.items():
            if isinstance(value, dict) and key in base_dict:
                self._deep_update(base_dict[key], value)
            else:
                base_dict[key] = value
    
    def objective_function(self, params: np.ndarray) -> float:
        """
        Multi-objective fitness function for IBFD antenna optimization.
        
        Args:
            params: Parameter vector to evaluate
            
        Returns:
            Fitness value (higher is better)
        """
        self.evaluation_count += 1
        
        # Convert parameter array to dictionary
        param_names = list(self.config['parameters'].keys())
        param_dict = dict(zip(param_names, params))
        
        try:
            # Simulate antenna performance
            performance = self._simulate_antenna_performance(param_dict)
            
            # Calculate multi-objective fitness
            fitness = self._calculate_multi_objective_fitness(performance)
            
            # Apply constraints
            penalty = self._calculate_constraint_penalty(param_dict, performance)
            
            total_fitness = fitness - penalty
            
            # Store best solution
            if not self.best_solutions_history or total_fitness > max(self.best_solutions_history):
                self.best_solutions_history.append(total_fitness)
            
            return total_fitness
            
        except Exception as e:
            print(f"Evaluation error: {e}")
            return -1000.0  # Large penalty for invalid solutions
    
    def _simulate_antenna_performance(self, params: Dict[str, float]) -> Dict[str, float]:
        """
        Simulate antenna performance for given parameters.
        This is a simplified model - would interface with full EM simulation in practice.
        """
        # Frequency range
        frequencies = np.linspace(5.2e9, 5.8e9, 61)
        center_freq = 5.5e9
        
        # Calculate isolation based on design parameters
        isolation = self._calculate_isolation_model(params, center_freq)
        
        # Calculate VSWR based on element dimensions
        vswr = self._calculate_vswr_model(params, frequencies)
        
        # Calculate efficiency
        efficiency = self._calculate_efficiency_model(params)
        
        # Calculate bandwidth
        bandwidth = self._calculate_bandwidth_model(params)
        
        # Calculate beam characteristics
        beamwidth = self._calculate_beamwidth_model(params)
        
        performance = {
            'isolation': isolation,
            'vswr_max': np.max(vswr),
            'vswr_mean': np.mean(vswr),
            'efficiency': efficiency,
            'bandwidth': bandwidth,
            'beamwidth': beamwidth,
            'gain': self._calculate_gain_model(params),
            'xpd': self._calculate_xpd_model(params)
        }
        
        return performance
    
    def _calculate_isolation_model(self, params: Dict[str, float], frequency: float) -> float:
        """Simplified isolation calculation model."""
        # Base isolation from physical separation
        base_isolation = 35.0  # dB from 84mm separation
        
        # Barrier contribution
        barrier_height = params['barrier_height']
        barrier_width = params['barrier_width']
        
        # Height contribution (more height = more isolation)
        height_contribution = 20.0 * (barrier_height / 0.027)
        
        # Width contribution (optimal around 5-7mm)
        optimal_width = 0.006
        width_factor = 1.0 - 2.0 * abs(barrier_width - optimal_width) / optimal_width
        width_contribution = 10.0 * max(0, width_factor)
        
        # EBG contribution
        ebg_period = params['ebg_period']
        ebg_patch_size = params['ebg_patch_size']
        
        # EBG resonance around target frequency
        c = 3e8
        wavelength = c / frequency
        optimal_period = wavelength / 12  # λ/12 periodicity
        
        period_factor = 1.0 - 2.0 * abs(ebg_period - optimal_period) / optimal_period
        ebg_contribution = 15.0 * max(0, period_factor)
        
        # Element spacing contribution
        element_spacing = params['element_spacing']
        spacing_contribution = 5.0 * (element_spacing / 0.054)  # Normalized to nominal
        
        # Substrate effects
        substrate_height = params['substrate_height']
        substrate_contribution = 3.0 * (substrate_height / 0.0016)
        
        # Total isolation
        total_isolation = (base_isolation + height_contribution + width_contribution + 
                         ebg_contribution + spacing_contribution + substrate_contribution)
        
        # Add some realistic variation
        variation = np.random.normal(0, 1.0)  # ±1 dB variation
        
        return total_isolation + variation
    
    def _calculate_vswr_model(self, params: Dict[str, float], frequencies: np.ndarray) -> np.ndarray:
        """Simplified VSWR calculation model."""
        element_length = params['element_length']
        element_width = params['element_width']
        substrate_height = params['substrate_height']
        
        c = 3e8
        er_eff = 3.0  # Effective permittivity approximation
        
        # Resonant frequency based on element length
        f_res = c / (2 * element_length * np.sqrt(er_eff))
        
        # VSWR calculation (simplified)
        vswr_array = np.zeros_like(frequencies)
        
        for i, freq in enumerate(frequencies):
            # Frequency deviation from resonance
            f_dev = abs(freq - f_res) / f_res
            
            # VSWR increases with frequency deviation
            vswr_base = 1.0 + 2.0 * f_dev
            
            # Width effects (optimal around 27mm)
            width_factor = 1.0 + 0.5 * abs(element_width - 0.027) / 0.027
            
            # Substrate height effects
            height_factor = 1.0 + 0.2 * abs(substrate_height - 0.0016) / 0.0016
            
            vswr_array[i] = vswr_base * width_factor * height_factor
        
        return vswr_array
    
    def _calculate_efficiency_model(self, params: Dict[str, float]) -> float:
        """Simplified efficiency calculation model."""
        # Base efficiency
        base_efficiency = 0.85
        
        # Element size effects
        element_length = params['element_length']
        element_width = params['element_width']
        
        # Optimal size around 27mm for 5.5 GHz
        size_factor = 1.0 - 0.1 * (abs(element_length - 0.027) / 0.027 + 
                                   abs(element_width - 0.027) / 0.027)
        
        # Substrate losses
        substrate_height = params['substrate_height']
        substrate_factor = 1.0 - 0.05 * abs(substrate_height - 0.0016) / 0.0016
        
        efficiency = base_efficiency * max(0.5, size_factor) * max(0.7, substrate_factor)
        
        return min(0.95, efficiency)  # Cap at 95%
    
    def _calculate_bandwidth_model(self, params: Dict[str, float]) -> float:
        """Simplified bandwidth calculation model."""
        substrate_height = params['substrate_height']
        element_width = params['element_width']
        
        # Thicker substrate and wider elements increase bandwidth
        base_bandwidth = 0.4e9  # 400 MHz base
        
        height_factor = substrate_height / 0.0016
        width_factor = element_width / 0.027
        
        bandwidth = base_bandwidth * (1.0 + 0.5 * height_factor + 0.3 * width_factor)
        
        return min(1.0e9, bandwidth)  # Cap at 1 GHz
    
    def _calculate_beamwidth_model(self, params: Dict[str, float]) -> float:
        """Simplified beamwidth calculation model."""
        element_spacing = params['element_spacing']
        
        # Larger spacing narrows beamwidth
        base_beamwidth = 60.0  # degrees
        
        spacing_factor = 0.054 / element_spacing  # Inverse relationship
        
        beamwidth = base_beamwidth * spacing_factor
        
        return beamwidth
    
    def _calculate_gain_model(self, params: Dict[str, float]) -> float:
        """Simplified gain calculation model."""
        efficiency = self._calculate_efficiency_model(params)
        beamwidth = self._calculate_beamwidth_model(params)
        
        # Theoretical directivity for 4-element array
        base_directivity = 6.0  # dB (4 elements)
        
        # Beamwidth correction
        beamwidth_factor = 60.0 / beamwidth  # Narrower beam = higher gain
        
        gain = base_directivity + 10 * np.log10(efficiency) + 10 * np.log10(beamwidth_factor)
        
        return max(0, gain)
    
    def _calculate_xpd_model(self, params: Dict[str, float]) -> float:
        """Simplified cross-polarization discrimination model."""
        element_length = params['element_length']
        element_width = params['element_width']
        
        # Square elements have better polarization purity
        aspect_ratio = element_length / element_width
        symmetry_factor = 1.0 / (1.0 + abs(aspect_ratio - 1.0))
        
        base_xpd = 25.0  # dB
        
        xpd = base_xpd * symmetry_factor
        
        return xpd
    
    def _calculate_multi_objective_fitness(self, performance: Dict[str, float]) -> float:
        """Calculate multi-objective fitness value."""
        fitness = 0.0
        objectives = self.config['objectives']
        
        for obj_name, obj_config in objectives.items():
            if obj_name not in performance:
                continue
            
            value = performance[obj_name]
            target = obj_config['target']
            weight = obj_config['weight']
            obj_type = obj_config['type']
            
            if obj_type == 'maximize':
                # Reward exceeding target
                normalized_value = min(2.0, value / target)
                contribution = weight * normalized_value
            elif obj_type == 'minimize':
                # Reward being below target
                normalized_value = max(0.1, target / max(value, target * 0.1))
                contribution = weight * normalized_value
            else:
                contribution = 0.0
            
            fitness += contribution
        
        return fitness
    
    def _calculate_constraint_penalty(self, params: Dict[str, float], 
                                   performance: Dict[str, float]) -> float:
        """Calculate penalty for constraint violations."""
        penalty = 0.0
        constraints = self.config['constraints']
        
        # Dimensional constraints
        total_length = 2 * params['element_spacing'] + params['element_length']
        if total_length > constraints['max_dimension']:
            penalty += 100.0 * (total_length - constraints['max_dimension'])
        
        if params['barrier_height'] > constraints['max_height']:
            penalty += 100.0 * (params['barrier_height'] - constraints['max_height'])
        
        # Performance constraints
        if performance['isolation'] < constraints['min_isolation']:
            penalty += 50.0 * (constraints['min_isolation'] - performance['isolation'])
        
        if performance['vswr_max'] > constraints['max_vswr']:
            penalty += 20.0 * (performance['vswr_max'] - constraints['max_vswr'])
        
        # Parameter consistency constraints
        if params['ebg_patch_size'] >= params['ebg_period']:
            penalty += 100.0  # EBG patch must be smaller than period
        
        return penalty
    
    def optimize(self, max_evaluations: Optional[int] = None) -> OptimizationResult:
        """
        Run the genetic algorithm optimization.
        
        Args:
            max_evaluations: Maximum number of function evaluations
            
        Returns:
            OptimizationResult containing optimization results
        """
        # Setup parameter bounds
        param_names = list(self.config['parameters'].keys())
        bounds = []
        
        for param in param_names:
            param_config = self.config['parameters'][param]
            bounds.append((param_config['min'], param_config['max']))
        
        # Reset evaluation counter
        self.evaluation_count = 0
        self.best_solutions_history = []
        self.convergence_history = []
        
        print(f"Starting optimization with {len(param_names)} parameters...")
        print(f"Parameter bounds: {dict(zip(param_names, bounds))}")
        
        try:
            # Use scipy's differential_evolution (robust genetic algorithm)
            result = differential_evolution(
                lambda x: -self.objective_function(x),  # Minimize negative fitness
                bounds,
                maxiter=self.config['optimization']['max_generations'],
                popsize=self.config['optimization']['population_size'] // len(bounds),
                mutation=(0.5, 1.0),
                recombination=self.config['optimization']['crossover_rate'],
                seed=42,
                atol=self.config['optimization']['convergence_tolerance'],
                callback=self._optimization_callback,
                disp=True
            )
            
            # Convert result to our format
            best_params = dict(zip(param_names, result.x))
            best_fitness = -result.fun  # Convert back to maximization
            
            optimization_result = OptimizationResult(
                best_params=best_params,
                best_fitness=best_fitness,
                convergence_history=self.convergence_history,
                generation_stats=[],  # Not available with differential_evolution
                total_evaluations=self.evaluation_count,
                success=result.success,
                message=result.message
            )
            
            print(f"Optimization completed successfully!")
            print(f"Total evaluations: {self.evaluation_count}")
            print(f"Best fitness: {best_fitness:.4f}")
            print(f"Best parameters:")
            for param, value in best_params.items():
                print(f"  {param}: {value:.6f}")
            
            return optimization_result
            
        except Exception as e:
            print(f"Optimization failed: {e}")
            
            optimization_result = OptimizationResult(
                best_params={},
                best_fitness=-np.inf,
                convergence_history=self.convergence_history,
                generation_stats=[],
                total_evaluations=self.evaluation_count,
                success=False,
                message=str(e)
            )
            
            return optimization_result
    
    def _optimization_callback(self, xk, convergence):
        """Callback function for optimization progress."""
        current_fitness = -self.objective_function(xk)
        self.convergence_history.append(current_fitness)
        
        if len(self.convergence_history) % 10 == 0:
            print(f"Generation {len(self.convergence_history)}: "
                  f"Best fitness = {current_fitness:.4f}, "
                  f"Evaluations = {self.evaluation_count}")
        
        return False  # Continue optimization
    
    def plot_convergence(self, result: OptimizationResult, save_path: Optional[str] = None):
        """Plot optimization convergence history."""
        plt.figure(figsize=(12, 8))
        
        # Convergence plot
        plt.subplot(2, 1, 1)
        plt.plot(result.convergence_history, 'b-', linewidth=2)
        plt.title('Optimization Convergence History')
        plt.xlabel('Generation')
        plt.ylabel('Fitness Value')
        plt.grid(True, alpha=0.3)
        
        # Best solutions history
        plt.subplot(2, 1, 2)
        if self.best_solutions_history:
            plt.plot(self.best_solutions_history, 'g-', linewidth=2)
            plt.title('Best Solutions History')
            plt.xlabel('Evaluation')
            plt.ylabel('Best Fitness')
            plt.grid(True, alpha=0.3)
        
        plt.tight_layout()
        
        if save_path:
            plt.savefig(save_path, dpi=300, bbox_inches='tight')
            print(f"Convergence plot saved to: {save_path}")
        
        plt.show()
    
    def analyze_parameter_sensitivity(self, result: OptimizationResult, 
                                    num_samples: int = 100) -> Dict[str, float]:
        """
        Analyze parameter sensitivity around optimal solution.
        
        Args:
            result: Optimization result
            num_samples: Number of samples for sensitivity analysis
            
        Returns:
            Dictionary of parameter sensitivities
        """
        if not result.success:
            print("Cannot analyze sensitivity: optimization was not successful")
            return {}
        
        print("Analyzing parameter sensitivity...")
        
        best_params = result.best_params
        param_names = list(best_params.keys())
        sensitivities = {}
        
        # Base fitness at optimal parameters
        base_params = np.array([best_params[name] for name in param_names])
        base_fitness = self.objective_function(base_params)
        
        # Analyze each parameter individually
        for i, param_name in enumerate(param_names):
            param_config = self.config['parameters'][param_name]
            param_range = param_config['max'] - param_config['min']
            
            # Create perturbation samples
            perturbations = np.linspace(-0.1 * param_range, 0.1 * param_range, num_samples)
            fitness_changes = []
            
            for perturbation in perturbations:
                perturbed_params = base_params.copy()
                perturbed_params[i] += perturbation
                
                # Check bounds
                if (perturbed_params[i] >= param_config['min'] and 
                    perturbed_params[i] <= param_config['max']):
                    
                    fitness = self.objective_function(perturbed_params)
                    fitness_changes.append(abs(fitness - base_fitness))
                else:
                    fitness_changes.append(0)
            
            # Calculate sensitivity as average fitness change per unit parameter change
            valid_changes = [fc for fc in fitness_changes if fc > 0]
            if valid_changes:
                sensitivity = np.mean(valid_changes) / (0.1 * param_range)
                sensitivities[param_name] = sensitivity
            else:
                sensitivities[param_name] = 0.0
        
        # Normalize sensitivities
        max_sensitivity = max(sensitivities.values()) if sensitivities else 1.0
        for param_name in sensitivities:
            sensitivities[param_name] /= max_sensitivity
        
        print("Parameter sensitivity analysis completed:")
        for param_name, sensitivity in sorted(sensitivities.items(), 
                                            key=lambda x: x[1], reverse=True):
            print(f"  {param_name}: {sensitivity:.4f}")
        
        return sensitivities

def main():
    """Main function for testing the genetic optimizer."""
    print("IBFD Genetic Algorithm Optimizer - Test Run")
    print("=" * 60)
    
    # Initialize optimizer
    optimizer = IBFDGeneticOptimizer()
    
    # Run optimization with limited generations for testing
    print("Running optimization (limited generations for testing)...")
    result = optimizer.optimize()
    
    if result.success:
        print("\nOptimization Results:")
        print(f"Best fitness: {result.best_fitness:.4f}")
        print(f"Total evaluations: {result.total_evaluations}")
        
        print("\nOptimal parameters:")
        for param, value in result.best_params.items():
            print(f"  {param}: {value:.6f}")
        
        # Test final performance
        print("\nFinal performance analysis:")
        performance = optimizer._simulate_antenna_performance(result.best_params)
        for metric, value in performance.items():
            print(f"  {metric}: {value:.4f}")
        
        # Parameter sensitivity analysis
        print("\nRunning parameter sensitivity analysis...")
        sensitivities = optimizer.analyze_parameter_sensitivity(result, num_samples=20)
        
        # Plot convergence
        try:
            optimizer.plot_convergence(result, 'optimization_convergence.png')
        except Exception as e:
            print(f"Could not generate plot: {e}")
    
    else:
        print(f"Optimization failed: {result.message}")
    
    print("\nGenetic optimizer test completed!")

if __name__ == "__main__":
    main()