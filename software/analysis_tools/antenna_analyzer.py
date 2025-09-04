#!/usr/bin/env python3
"""
IBFD Antenna Analysis Tools
Author: AI Developer
Date: September 4, 2025

This module provides comprehensive analysis tools for In-Band Full-Duplex (IBFD) antenna systems,
including S-parameter analysis, isolation calculations, radiation pattern processing, and 
optimization algorithms.
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.optimize import minimize, differential_evolution
from scipy.signal import find_peaks
import pandas as pd
from pathlib import Path
import json
from typing import Dict, List, Tuple, Optional, Any
import warnings

# Suppress warnings for cleaner output
warnings.filterwarnings('ignore')

class IBFDAntennaAnalyzer:
    """
    Comprehensive analyzer for IBFD antenna systems with focus on isolation enhancement
    and performance optimization.
    """
    
    def __init__(self, config_file: Optional[str] = None):
        """
        Initialize the IBFD antenna analyzer.
        
        Args:
            config_file: Path to configuration file with system parameters
        """
        self.config = self._load_config(config_file)
        self.frequency_range = np.linspace(5.2e9, 5.8e9, 601)  # 5.2-5.8 GHz
        self.s_parameters = {}
        self.isolation_data = {}
        self.radiation_patterns = {}
        
    def _load_config(self, config_file: Optional[str]) -> Dict[str, Any]:
        """Load configuration parameters."""
        default_config = {
            'frequency_range': {'start': 5.2e9, 'stop': 5.8e9, 'points': 601},
            'antenna_specs': {
                'element_size': 0.027,  # 27 mm
                'element_spacing': 0.054,  # 54 mm
                'total_width': 0.060,  # 60 mm
                'total_length': 0.168,  # 168 mm
                'max_height': 0.027,  # 27 mm
                'tx_rx_separation': 0.084  # 84 mm center-to-center
            },
            'material_properties': {
                'aluminum_conductivity': 3.56e7,  # S/m
                'substrate_permittivity': 4.0,
                'substrate_loss_tangent': 0.005,
                'copper_thickness': 0.035e-3  # 35 μm
            },
            'performance_targets': {
                'min_isolation': 65.0,  # dB
                'max_vswr': 2.0,
                'min_xpd': 20.0,  # dB
                'target_beamwidth': 60.0,  # degrees
                'min_efficiency': 0.8
            }
        }
        
        if config_file and Path(config_file).exists():
            with open(config_file, 'r') as f:
                user_config = json.load(f)
                default_config.update(user_config)
        
        return default_config
    
    def calculate_isolation(self, s_parameters: np.ndarray, tx_ports: List[int], 
                          rx_ports: List[int]) -> Dict[str, np.ndarray]:
        """
        Calculate isolation between transmitting and receiving ports.
        
        Args:
            s_parameters: Complex S-parameter matrix [freq × port × port]
            tx_ports: List of transmitting port indices (0-based)
            rx_ports: List of receiving port indices (0-based)
        
        Returns:
            Dictionary containing isolation analysis results
        """
        isolation_results = {}
        
        # Calculate isolation between all Tx-Rx port combinations
        isolation_matrix = np.zeros((len(tx_ports), len(rx_ports), len(self.frequency_range)))
        
        for i, tx_port in enumerate(tx_ports):
            for j, rx_port in enumerate(rx_ports):
                # Isolation = -|S_rx,tx|² in dB
                isolation_matrix[i, j, :] = -20 * np.log10(np.abs(s_parameters[:, rx_port, tx_port]))
        
        # Calculate statistics
        isolation_results['matrix'] = isolation_matrix
        isolation_results['min_isolation'] = np.min(isolation_matrix, axis=2)
        isolation_results['max_isolation'] = np.max(isolation_matrix, axis=2)
        isolation_results['mean_isolation'] = np.mean(isolation_matrix, axis=2)
        
        # Overall system isolation metrics
        isolation_results['worst_case'] = np.min(isolation_matrix)
        isolation_results['best_case'] = np.max(isolation_matrix)
        isolation_results['frequency_dependent_min'] = np.min(isolation_matrix, axis=(0,1))
        isolation_results['frequency_dependent_max'] = np.max(isolation_matrix, axis=(0,1))
        
        # Check if target isolation is met
        target_isolation = self.config['performance_targets']['min_isolation']
        isolation_results['meets_target'] = np.all(isolation_results['frequency_dependent_min'] >= target_isolation)
        isolation_results['target_margin'] = isolation_results['frequency_dependent_min'] - target_isolation
        
        return isolation_results
    
    def analyze_vswr(self, s_parameters: np.ndarray) -> Dict[str, np.ndarray]:
        """
        Analyze Voltage Standing Wave Ratio (VSWR) for all ports.
        
        Args:
            s_parameters: Complex S-parameter matrix
        
        Returns:
            Dictionary containing VSWR analysis results
        """
        num_ports = s_parameters.shape[1]
        vswr_results = {}
        
        # Calculate VSWR for each port
        vswr_matrix = np.zeros((num_ports, len(self.frequency_range)))
        
        for port in range(num_ports):
            s11 = s_parameters[:, port, port]  # Reflection coefficient
            gamma_mag = np.abs(s11)
            vswr_matrix[port, :] = (1 + gamma_mag) / (1 - gamma_mag)
        
        vswr_results['matrix'] = vswr_matrix
        vswr_results['max_vswr_per_port'] = np.max(vswr_matrix, axis=1)
        vswr_results['min_vswr_per_port'] = np.min(vswr_matrix, axis=1)
        vswr_results['mean_vswr_per_port'] = np.mean(vswr_matrix, axis=1)
        
        # System-wide VSWR metrics
        vswr_results['worst_case'] = np.max(vswr_matrix)
        vswr_results['frequency_dependent_max'] = np.max(vswr_matrix, axis=0)
        
        # Check VSWR target compliance
        target_vswr = self.config['performance_targets']['max_vswr']
        vswr_results['meets_target'] = np.all(vswr_results['frequency_dependent_max'] <= target_vswr)
        vswr_results['target_margin'] = target_vswr - vswr_results['frequency_dependent_max']
        
        return vswr_results
    
    def calculate_radiation_metrics(self, theta: np.ndarray, phi: np.ndarray, 
                                  gain_pattern: np.ndarray, polarization: str = 'copol') -> Dict[str, float]:
        """
        Calculate radiation pattern metrics including beamwidth, gain, and efficiency.
        
        Args:
            theta: Elevation angles in degrees
            phi: Azimuth angles in degrees
            gain_pattern: 3D gain pattern [theta × phi]
            polarization: Polarization component ('copol' or 'xpol')
        
Returns:
            Dictionary containing radiation pattern metrics
        """
        metrics = {}
        
        # Convert to radians for calculations
        theta_rad = np.deg2rad(theta)
        phi_rad = np.deg2rad(phi)
        
        # Find maximum gain and its location
        max_gain_idx = np.unravel_index(np.argmax(gain_pattern), gain_pattern.shape)
        metrics['max_gain'] = gain_pattern[max_gain_idx]
        metrics['max_gain_theta'] = theta[max_gain_idx[0]]
        metrics['max_gain_phi'] = phi[max_gain_idx[1]]
        
        # Calculate Half-Power Beamwidth (HPBW)
        half_power_level = metrics['max_gain'] - 3.0  # 3 dB down from peak
        
        # HPBW in elevation plane (φ = 0°)
        phi_0_idx = np.argmin(np.abs(phi))
        elevation_pattern = gain_pattern[:, phi_0_idx]
        elevation_half_power = elevation_pattern >= half_power_level
        
        if np.any(elevation_half_power):
            theta_indices = np.where(elevation_half_power)[0]
            metrics['hpbw_elevation'] = theta[theta_indices[-1]] - theta[theta_indices[0]]
        else:
            metrics['hpbw_elevation'] = 0.0
        
        # HPBW in azimuth plane (θ at maximum gain)
        theta_max_idx = max_gain_idx[0]
        azimuth_pattern = gain_pattern[theta_max_idx, :]
        azimuth_half_power = azimuth_pattern >= half_power_level
        
        if np.any(azimuth_half_power):
            phi_indices = np.where(azimuth_half_power)[0]
            # Handle wraparound for azimuth
            if len(phi_indices) > 1 and phi_indices[-1] - phi_indices[0] > len(phi) / 2:
                # Beamwidth spans 0° (wraparound case)
                metrics['hpbw_azimuth'] = 360 - (phi[phi_indices[-1]] - phi[phi_indices[0]])
            else:
                metrics['hpbw_azimuth'] = phi[phi_indices[-1]] - phi[phi_indices[0]]
        else:
            metrics['hpbw_azimuth'] = 0.0
        
        # Front-to-Back Ratio (FBR)
        # Find back direction (180° from main beam)
        back_theta_idx = max_gain_idx[0]  # Same elevation
        back_phi_idx = (max_gain_idx[1] + len(phi) // 2) % len(phi)  # 180° in azimuth
        back_gain = gain_pattern[back_theta_idx, back_phi_idx]
        metrics['front_to_back_ratio'] = metrics['max_gain'] - back_gain
        
        # Calculate directivity and efficiency (requires total radiated power)
        # Numerical integration over sphere
        total_power = 0.0
        for i in range(len(theta)):
            for j in range(len(phi)):
                # Linear power from dB gain
                linear_gain = 10**(gain_pattern[i, j] / 10)
                # Solid angle element
                d_omega = np.sin(theta_rad[i]) * np.deg2rad(theta[1] - theta[0]) * np.deg2rad(phi[1] - phi[0])
                total_power += linear_gain * d_omega
        
        # Directivity
        max_linear_gain = 10**(metrics['max_gain'] / 10)
        directivity_linear = 4 * np.pi * max_linear_gain / total_power if total_power > 0 else 0
        metrics['directivity'] = 10 * np.log10(directivity_linear) if directivity_linear > 0 else 0
        
        # Cross-polarization discrimination (if cross-pol data available)
        # This would need cross-pol pattern data to calculate properly
        metrics['cross_pol_discrimination'] = None  # Placeholder
        
        return metrics
    
    def optimize_isolation_structure(self, initial_params: Dict[str, float], 
                                   bounds: Dict[str, Tuple[float, float]],
                                   method: str = 'differential_evolution') -> Dict[str, Any]:
        """
        Optimize isolation structure parameters to maximize Tx-Rx isolation.
        
        Args:
            initial_params: Initial parameter values
            bounds: Parameter bounds for optimization
            method: Optimization method ('differential_evolution', 'minimize', etc.)
        
        Returns:
            Optimization results dictionary
        """
        def objective_function(params_array):
            """
            Objective function for isolation optimization.
            Returns negative isolation (for minimization).
            """
            # Convert parameter array to dictionary
            param_names = list(initial_params.keys())
            params = dict(zip(param_names, params_array))
            
            # Simulate antenna with current parameters
            # This is a simplified model - would interface with actual EM simulator
            isolation = self._simulate_isolation_simple_model(params)
            
            # Return negative isolation for minimization
            return -isolation
        
        # Prepare bounds for optimization
        bounds_array = [bounds[param] for param in initial_params.keys()]
        initial_array = [initial_params[param] for param in initial_params.keys()]
        
        # Run optimization
        if method == 'differential_evolution':
            result = differential_evolution(
                objective_function, 
                bounds_array, 
                maxiter=100,
                popsize=15,
                seed=42
            )
        elif method == 'minimize':
            result = minimize(
                objective_function,
                initial_array,
                bounds=bounds_array,
                method='L-BFGS-B'
            )
        else:
            raise ValueError(f"Unknown optimization method: {method}")
        
        # Convert result back to parameter dictionary
        param_names = list(initial_params.keys())
        optimized_params = dict(zip(param_names, result.x))
        
        optimization_results = {
            'optimized_parameters': optimized_params,
            'final_isolation': -result.fun,
            'optimization_success': result.success,
            'iterations': getattr(result, 'nit', None),
            'function_evaluations': result.nfev,
            'optimization_method': method,
            'convergence_message': getattr(result, 'message', str(result))
        }
        
        return optimization_results
    
    def _simulate_isolation_simple_model(self, params: Dict[str, float]) -> float:
        """
        Simplified isolation model for optimization.
        In practice, this would interface with full EM simulation.
        """
        # Simplified analytical model based on isolation structure parameters
        barrier_height = params.get('barrier_height', 0.020)
        barrier_width = params.get('barrier_width', 0.005)
        ebg_period = params.get('ebg_period', 0.015)
        
        # Base isolation from physical separation
        base_isolation = 40.0  # dB
        
        # Barrier contribution (empirical model)
        barrier_contribution = 15.0 * (barrier_height / 0.027) * np.log10(1 + barrier_width / 0.001)
        
        # EBG structure contribution
        ebg_contribution = 10.0 * np.sin(np.pi * ebg_period / 0.020)**2
        
        # Frequency dependence (simplified)
        freq_factor = 1.0 + 0.1 * np.sin(2 * np.pi * 5.5e9 / 1e9)
        
        total_isolation = (base_isolation + barrier_contribution + ebg_contribution) * freq_factor
        
        return total_isolation
    
    def generate_report(self, analysis_results: Dict[str, Any], output_dir: str = "documentation/reports"):
        """
        Generate comprehensive analysis report.
        
        Args:
            analysis_results: Dictionary containing all analysis results
            output_dir: Output directory for report files
        """
        output_path = Path(output_dir)
        output_path.mkdir(parents=True, exist_ok=True)
        
        # Generate plots
        self._plot_isolation_analysis(analysis_results.get('isolation'), output_path)
        self._plot_vswr_analysis(analysis_results.get('vswr'), output_path)
        self._plot_radiation_patterns(analysis_results.get('radiation'), output_path)
        
        # Generate summary report
        self._generate_summary_report(analysis_results, output_path)
    
    def _plot_isolation_analysis(self, isolation_data: Dict, output_path: Path):
        """Generate isolation analysis plots."""
        if not isolation_data:
            return
        
        fig, (ax1, ax2) = plt.subplots(2, 1, figsize=(12, 8))
        
        # Frequency-dependent isolation
        frequencies_ghz = self.frequency_range / 1e9
        ax1.plot(frequencies_ghz, isolation_data['frequency_dependent_min'], 'b-', linewidth=2, label='Minimum Isolation')
        ax1.plot(frequencies_ghz, isolation_data['frequency_dependent_max'], 'g-', linewidth=2, label='Maximum Isolation')
        ax1.axhline(y=self.config['performance_targets']['min_isolation'], color='r', linestyle='--', label='Target (65 dB)')
        ax1.set_xlabel('Frequency (GHz)')
        ax1.set_ylabel('Isolation (dB)')
        ax1.set_title('Tx-Rx Isolation vs Frequency')
        ax1.grid(True, alpha=0.3)
        ax1.legend()
        
        # Isolation matrix heatmap
        im = ax2.imshow(isolation_data['min_isolation'], cmap='viridis', aspect='auto')
        ax2.set_xlabel('Rx Port Index')
        ax2.set_ylabel('Tx Port Index')
        ax2.set_title('Minimum Isolation Matrix (dB)')
        plt.colorbar(im, ax=ax2, label='Isolation (dB)')
        
        plt.tight_layout()
        plt.savefig(output_path / 'isolation_analysis.png', dpi=300, bbox_inches='tight')
        plt.close()
    
    def _plot_vswr_analysis(self, vswr_data: Dict, output_path: Path):
        """Generate VSWR analysis plots."""
        if not vswr_data:
            return
        
        fig, ax = plt.subplots(1, 1, figsize=(12, 6))
        
        frequencies_ghz = self.frequency_range / 1e9
        
        # Plot VSWR for each port
        for port in range(vswr_data['matrix'].shape[0]):
            ax.plot(frequencies_ghz, vswr_data['matrix'][port, :], linewidth=2, label=f'Port {port+1}')
        
        ax.axhline(y=self.config['performance_targets']['max_vswr'], color='r', linestyle='--', linewidth=2, label='Target (2:1)')
        ax.set_xlabel('Frequency (GHz)')
        ax.set_ylabel('VSWR')
        ax.set_title('VSWR vs Frequency for All Ports')
        ax.grid(True, alpha=0.3)
        ax.legend()
        ax.set_ylim([1, min(5, np.max(vswr_data['matrix']) * 1.1)])
        
        plt.tight_layout()
        plt.savefig(output_path / 'vswr_analysis.png', dpi=300, bbox_inches='tight')
        plt.close()
    
    def _plot_radiation_patterns(self, radiation_data: Dict, output_path: Path):
        """Generate radiation pattern plots."""
        if not radiation_data:
            return
        
        # This would plot actual radiation pattern data
        # Placeholder for radiation pattern visualization
        fig, ax = plt.subplots(1, 1, figsize=(10, 8), subplot_kw=dict(projection='polar'))
        
        # Example pattern (would use actual data)
        theta = np.linspace(0, 2*np.pi, 360)
        pattern = 20 * np.log10(np.abs(np.cos(theta/2)**2))
        
        ax.plot(theta, pattern, linewidth=2)
        ax.set_ylim([-40, 0])
        ax.set_title('Example Radiation Pattern')
        ax.grid(True)
        
        plt.savefig(output_path / 'radiation_patterns.png', dpi=300, bbox_inches='tight')
        plt.close()
    
    def _generate_summary_report(self, analysis_results: Dict, output_path: Path):
        """Generate text summary report."""
        report_content = f"""
# IBFD Antenna Analysis Report
Generated: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}

## System Configuration
- Operating Frequency: {self.config['frequency_range']['start']/1e9:.1f} - {self.config['frequency_range']['stop']/1e9:.1f} GHz
- Antenna Dimensions: {self.config['antenna_specs']['total_width']*1000:.1f} × {self.config['antenna_specs']['total_length']*1000:.1f} × {self.config['antenna_specs']['max_height']*1000:.1f} mm
- Element Size: {self.config['antenna_specs']['element_size']*1000:.1f} mm
- Element Spacing: {self.config['antenna_specs']['element_spacing']*1000:.1f} mm

## Performance Summary
"""
        
        if 'isolation' in analysis_results:
            isolation = analysis_results['isolation']
            report_content += f"""
### Isolation Performance
- Worst-case Isolation: {isolation['worst_case']:.1f} dB
- Best-case Isolation: {isolation['best_case']:.1f} dB
- Target Achievement: {'PASS' if isolation['meets_target'] else 'FAIL'}
- Minimum Target Margin: {np.min(isolation['target_margin']):.1f} dB
"""
        
        if 'vswr' in analysis_results:
            vswr = analysis_results['vswr']
            report_content += f"""
### VSWR Performance
- Worst-case VSWR: {vswr['worst_case']:.2f}:1
- Target Achievement: {'PASS' if vswr['meets_target'] else 'FAIL'}
- Maximum Target Margin: {np.max(vswr['target_margin']):.2f}
"""
        
        report_content += f"""
## Recommendations
1. If isolation target is not met, consider:
   - Increasing isolation barrier height
   - Adding EBG structures to suppress surface waves
   - Optimizing element spacing and positioning
   
2. For VSWR improvement:
   - Fine-tune matching networks
   - Optimize element dimensions
   - Consider substrate thickness adjustments

3. Next steps:
   - Perform full-wave EM simulation validation
   - Fabricate and test prototype
   - Conduct measurement validation
"""
        
        with open(output_path / 'analysis_summary.md', 'w') as f:
            f.write(report_content)

def main():
    """Main function for testing the analyzer."""
    print("IBFD Antenna Analyzer - Test Run")
    print("=" * 50)
    
    # Initialize analyzer
    analyzer = IBFDAntennaAnalyzer()
    
    # Generate example S-parameter data for testing
    num_ports = 8
    num_freq = len(analyzer.frequency_range)
    
    # Create synthetic S-parameter matrix
    np.random.seed(42)
    s_params = (np.random.randn(num_freq, num_ports, num_ports) + 
                1j * np.random.randn(num_freq, num_ports, num_ports)) * 0.1
    
    # Make diagonal elements (reflection coefficients) more realistic
    for i in range(num_ports):
        s_params[:, i, i] = -10 + 5 * np.random.randn(num_freq) + 1j * np.random.randn(num_freq)
        s_params[:, i, i] = np.exp(1j * np.angle(s_params[:, i, i])) * np.abs(s_params[:, i, i]) * 0.1
    
    # Simulate high isolation between Tx (0-3) and Rx (4-7) ports
    tx_ports = [0, 1, 2, 3]
    rx_ports = [4, 5, 6, 7]
    
    for tx in tx_ports:
        for rx in rx_ports:
            # High isolation (low coupling)
            s_params[:, rx, tx] = (np.random.randn(num_freq) + 1j * np.random.randn(num_freq)) * 1e-4
            s_params[:, tx, rx] = s_params[:, rx, tx]  # Reciprocity
    
    # Perform analysis
    print("Analyzing isolation performance...")
    isolation_results = analyzer.calculate_isolation(s_params, tx_ports, rx_ports)
    
    print("Analyzing VSWR performance...")
    vswr_results = analyzer.analyze_vswr(s_params)
    
    # Test optimization
    print("Testing isolation structure optimization...")
    initial_params = {
        'barrier_height': 0.020,
        'barrier_width': 0.005,
        'ebg_period': 0.015
    }
    
    bounds = {
        'barrier_height': (0.010, 0.027),
        'barrier_width': (0.002, 0.010),
        'ebg_period': (0.010, 0.025)
    }
    
    optimization_results = analyzer.optimize_isolation_structure(initial_params, bounds)
    
    # Generate report
    analysis_data = {
        'isolation': isolation_results,
        'vswr': vswr_results,
        'optimization': optimization_results
    }
    
    print("Generating analysis report...")
    analyzer.generate_report(analysis_data)
    
    # Print summary
    print("\nAnalysis Summary:")
    print(f"Worst-case isolation: {isolation_results['worst_case']:.1f} dB")
    print(f"Best-case isolation: {isolation_results['best_case']:.1f} dB")
    print(f"Isolation target met: {isolation_results['meets_target']}")
    print(f"Worst-case VSWR: {vswr_results['worst_case']:.2f}:1")
    print(f"VSWR target met: {vswr_results['meets_target']}")
    print(f"Optimized isolation: {optimization_results['final_isolation']:.1f} dB")
    print(f"\nOptimized parameters:")
    for param, value in optimization_results['optimized_parameters'].items():
        print(f"  {param}: {value:.4f}")
    
    print(f"\nReport files saved to: documentation/reports/")

if __name__ == "__main__":
    main()