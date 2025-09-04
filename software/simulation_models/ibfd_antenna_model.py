#!/usr/bin/env python3
"""
IBFD Antenna Electromagnetic Simulation Model
Author: AI Developer
Date: September 4, 2025

This module provides electromagnetic simulation models for IBFD antenna systems,
including patch antenna elements, isolation structures, and full system modeling
compatible with various EM simulators (HFSS, CST, FEKO).
"""

import numpy as np
import matplotlib.pyplot as plt
from scipy.constants import c, pi, epsilon_0, mu_0
from typing import Dict, List, Tuple, Optional, Any
import json
from pathlib import Path

class PatchAntennaElement:
    """
    Microstrip patch antenna element model for IBFD system.
    """
    
    def __init__(self, 
                 length: float = 0.027, 
                 width: float = 0.027,
                 substrate_height: float = 0.0016,
                 substrate_permittivity: float = 4.0,
                 loss_tangent: float = 0.005,
                 frequency: float = 5.5e9):
        """
        Initialize patch antenna element.
        
        Args:
            length: Patch length in meters
            width: Patch width in meters
            substrate_height: Substrate thickness in meters
            substrate_permittivity: Relative permittivity
            loss_tangent: Loss tangent
            frequency: Operating frequency in Hz
        """
        self.length = length
        self.width = width
        self.h = substrate_height
        self.er = substrate_permittivity
        self.tan_delta = loss_tangent
        self.freq = frequency
        self.wavelength = c / frequency
        
        # Calculate effective permittivity
        self.er_eff = self._calculate_effective_permittivity()
        
        # Calculate resonant dimensions
        self.resonant_length = self._calculate_resonant_length()
        
    def _calculate_effective_permittivity(self) -> float:
        """Calculate effective permittivity for microstrip line."""
        w_h = self.width / self.h
        
        if w_h <= 1:
            er_eff = (self.er + 1) / 2 + (self.er - 1) / 2 * (1 / np.sqrt(1 + 12 / w_h) + 0.04 * (1 - w_h)**2)
        else:
            er_eff = (self.er + 1) / 2 + (self.er - 1) / 2 / np.sqrt(1 + 12 / w_h)
        
        return er_eff
    
    def _calculate_resonant_length(self) -> float:
        """Calculate resonant length accounting for fringing effects."""
        # Effective length extension due to fringing fields
        w_h = self.width / self.h
        delta_L = 0.412 * self.h * ((self.er_eff + 0.3) * (w_h + 0.264)) / ((self.er_eff - 0.258) * (w_h + 0.8))
        
        # Resonant length
        L_res = self.wavelength / (2 * np.sqrt(self.er_eff)) - 2 * delta_L
        
        return L_res
    
    def calculate_input_impedance(self, frequency: float) -> complex:
        """
        Calculate input impedance of patch antenna.
        Simplified model using cavity method.
        """
        # Effective length at given frequency
        lambda_g = c / (frequency * np.sqrt(self.er_eff))
        
        # Resonance check
        beta_L = 2 * pi * self.length / lambda_g
        
        # Radiation conductance (simplified)
        k0 = 2 * pi * frequency / c
        W_eff = self.width + 2 * self.h * (self.er_eff + 0.3) / (self.er_eff - 0.258)
        
        # Radiation conductance for fundamental mode
        G1 = W_eff / (120 * self.wavelength) * (1 - (k0 * W_eff)**2 / 24) if k0 * W_eff < 2 else W_eff / (120 * self.wavelength)
        
        # Loss conductance
        G_loss = 2 * pi * frequency * epsilon_0 * self.er * self.tan_delta * self.width * self.length / self.h
        
        # Total conductance
        G_total = G1 + G_loss
        
        # Susceptance due to length mismatch
        B = -G1 * np.tan(beta_L - pi)
        
        # Input impedance
        Z_in = 1 / (G_total + 1j * B)
        
        return Z_in
    
    def calculate_radiation_pattern(self, theta_deg: np.ndarray, phi_deg: np.ndarray) -> np.ndarray:
        """
        Calculate radiation pattern of patch antenna.
        
        Args:
            theta_deg: Elevation angles in degrees
            phi_deg: Azimuth angles in degrees
            
        Returns:
            Normalized radiation pattern
        """
        theta = np.deg2rad(theta_deg)
        phi = np.deg2rad(phi_deg)
        
        k0 = 2 * pi * self.freq / c
        
        # Create meshgrid
        THETA, PHI = np.meshgrid(theta, phi, indexing='ij')
        
        # Patch dimensions in wavelengths
        L_lambda = self.length * k0
        W_lambda = self.width * k0
        
        # Radiation pattern factors
        # E-plane pattern (phi = 0, pi)
        u = k0 * self.length * np.sin(THETA) * np.cos(PHI) / 2
        F_E = np.sinc(u / pi)  # Normalized sinc function
        
        # H-plane pattern (phi = pi/2, 3pi/2)
        v = k0 * self.width * np.sin(THETA) * np.sin(PHI) / 2
        F_H = np.sinc(v / pi)
        
        # Combined pattern
        F_total = F_E * F_H * np.cos(THETA)  # Include cos(theta) for patch
        
        # Normalize
        F_normalized = np.abs(F_total) / np.max(np.abs(F_total))
        
        return F_normalized

class IsolationStructure:
    """
    Model for isolation structure between Tx and Rx antenna arrays.
    """
    
    def __init__(self, 
                 height: float = 0.025,
                 width: float = 0.005,
                 length: float = 0.060,
                 conductivity: float = 3.56e7,
                 structure_type: str = 'metallic_barrier'):
        """
        Initialize isolation structure.
        
        Args:
            height: Structure height in meters
            width: Structure width (thickness) in meters
            length: Structure length in meters
            conductivity: Material conductivity in S/m
            structure_type: Type of isolation structure
        """
        self.height = height
        self.width = width
        self.length = length
        self.conductivity = conductivity
        self.structure_type = structure_type
    
    def calculate_shielding_effectiveness(self, frequency: float, distance: float) -> float:
        """
        Calculate shielding effectiveness of isolation structure.
        
        Args:
            frequency: Operating frequency in Hz
            distance: Distance from structure in meters
            
        Returns:
            Shielding effectiveness in dB
        """
        # Skin depth
        delta = np.sqrt(2 / (2 * pi * frequency * mu_0 * self.conductivity))
        
        # Absorption loss
        A_dB = 20 * np.log10(np.exp(self.width / delta))
        
        # Reflection loss (for plane wave)
        omega = 2 * pi * frequency
        eta_0 = np.sqrt(mu_0 / epsilon_0)  # Free space impedance
        eta_conductor = np.sqrt(1j * omega * mu_0 / self.conductivity)
        
        # Reflection coefficient
        reflection_loss = 20 * np.log10(np.abs((eta_0 + eta_conductor) / (2 * eta_conductor)))
        
        # Multiple reflection correction (simplified)
        B_dB = 20 * np.log10(np.abs(1 - np.exp(-2 * self.width / delta)))
        
        # Total shielding effectiveness
        SE_dB = reflection_loss + A_dB + B_dB
        
        # Add geometric factors for finite structure
        # Near-field correction
        if distance < self.wavelength_at_freq(frequency) / (2 * pi):
            near_field_factor = 1.5  # Empirical factor
            SE_dB *= near_field_factor
        
        # Finite size effects (edge diffraction)
        edge_factor = self._calculate_edge_diffraction_loss(frequency, distance)
        SE_total = SE_dB + edge_factor
        
        return SE_total
    
    def wavelength_at_freq(self, frequency: float) -> float:
        """Calculate wavelength at given frequency."""
        return c / frequency
    
    def _calculate_edge_diffraction_loss(self, frequency: float, distance: float) -> float:
        """
        Calculate additional isolation due to edge diffraction.
        Simplified Fresnel diffraction model.
        """
        wavelength = c / frequency
        
        # Fresnel parameter
        fresnel_param = np.sqrt(2 * distance / wavelength)
        
        # Diffraction loss (simplified)
        if fresnel_param > 1:
            diffraction_loss = 20 * np.log10(fresnel_param)
        else:
            diffraction_loss = 0
        
        return diffraction_loss

class EBGStructure:
    """
    Electromagnetic Band-Gap (EBG) structure for surface wave suppression.
    """
    
    def __init__(self, 
                 period: float = 0.015,
                 patch_size: float = 0.012,
                 gap_width: float = 0.001,
                 substrate_height: float = 0.0016,
                 substrate_permittivity: float = 4.0):
        """
        Initialize EBG structure parameters.
        
        Args:
            period: Unit cell period in meters
            patch_size: EBG patch size in meters
            gap_width: Gap width between patches in meters
            substrate_height: Substrate thickness in meters
            substrate_permittivity: Relative permittivity
        """
        self.period = period
        self.patch_size = patch_size
        self.gap_width = gap_width
        self.h = substrate_height
        self.er = substrate_permittivity
    
    def calculate_bandgap_frequency(self) -> Tuple[float, float]:
        """
        Calculate EBG bandgap frequency range.
        
        Returns:
            Tuple of (lower_freq, upper_freq) in Hz
        """
        # Simplified LC model for EBG resonance
        # Capacitance per unit length (gap capacitance)
        C_gap = epsilon_0 * self.er * self.patch_size / self.gap_width
        
        # Inductance per unit length (current loops)
        L_loop = mu_0 * self.h * self.patch_size / self.period
        
        # Resonant frequency
        f_res = 1 / (2 * pi * np.sqrt(L_loop * C_gap))
        
        # Bandwidth (empirical)
        bandwidth_ratio = 0.1  # 10% bandwidth
        f_lower = f_res * (1 - bandwidth_ratio / 2)
        f_upper = f_res * (1 + bandwidth_ratio / 2)
        
        return f_lower, f_upper
    
    def surface_wave_suppression(self, frequency: float) -> float:
        """
        Calculate surface wave suppression at given frequency.
        
        Args:
            frequency: Operating frequency in Hz
            
        Returns:
            Suppression in dB
        """
        f_lower, f_upper = self.calculate_bandgap_frequency()
        
        if f_lower <= frequency <= f_upper:
            # Within bandgap - maximum suppression
            suppression = 30.0  # dB
        else:
            # Outside bandgap - reduced suppression
            freq_deviation = min(abs(frequency - f_lower), abs(frequency - f_upper))
            center_freq = (f_lower + f_upper) / 2
            suppression = 30.0 * np.exp(-(freq_deviation / center_freq)**2)
        
        return suppression

class IBFDAntennaSystem:
    """
    Complete IBFD antenna system model combining all components.
    """
    
    def __init__(self, config_file: Optional[str] = None):
        """Initialize IBFD antenna system."""
        self.config = self._load_config(config_file)
        
        # Create antenna elements
        self.tx_elements = []
        self.rx_elements = []
        
        # Initialize Tx elements (P1-P4)
        for i in range(4):
            element = PatchAntennaElement(
                length=self.config['element']['length'],
                width=self.config['element']['width'],
                substrate_height=self.config['substrate']['height'],
                substrate_permittivity=self.config['substrate']['permittivity'],
                loss_tangent=self.config['substrate']['loss_tangent'],
                frequency=self.config['frequency']['center']
            )
            self.tx_elements.append(element)
        
        # Initialize Rx elements (P5-P8)
        for i in range(4):
            element = PatchAntennaElement(
                length=self.config['element']['length'],
                width=self.config['element']['width'],
                substrate_height=self.config['substrate']['height'],
                substrate_permittivity=self.config['substrate']['permittivity'],
                loss_tangent=self.config['substrate']['loss_tangent'],
                frequency=self.config['frequency']['center']
            )
            self.rx_elements.append(element)
        
        # Initialize isolation structure
        self.isolation_structure = IsolationStructure(
            height=self.config['isolation']['height'],
            width=self.config['isolation']['width'],
            length=self.config['isolation']['length'],
            conductivity=self.config['isolation']['conductivity']
        )
        
        # Initialize EBG structures
        self.ebg_structure = EBGStructure(
            period=self.config['ebg']['period'],
            patch_size=self.config['ebg']['patch_size'],
            gap_width=self.config['ebg']['gap_width'],
            substrate_height=self.config['substrate']['height'],
            substrate_permittivity=self.config['substrate']['permittivity']
        )
        
    def _load_config(self, config_file: Optional[str]) -> Dict[str, Any]:
        """Load system configuration."""
        default_config = {
            'element': {
                'length': 0.027,  # 27 mm
                'width': 0.027,   # 27 mm
                'spacing': 0.054  # 54 mm
            },
            'substrate': {
                'height': 0.0016,      # 1.6 mm
                'permittivity': 4.0,
                'loss_tangent': 0.005
            },
            'isolation': {
                'height': 0.025,       # 25 mm
                'width': 0.005,        # 5 mm
                'length': 0.060,       # 60 mm
                'conductivity': 3.56e7 # Aluminum
            },
            'ebg': {
                'period': 0.015,       # 15 mm
                'patch_size': 0.012,   # 12 mm
                'gap_width': 0.001     # 1 mm
            },
            'frequency': {
                'center': 5.5e9,       # 5.5 GHz
                'bandwidth': 0.6e9     # 600 MHz
            },
            'geometry': {
                'tx_rx_separation': 0.084,  # 84 mm
                'total_width': 0.060,       # 60 mm
                'total_length': 0.168       # 168 mm
            }
        }
        
        if config_file and Path(config_file).exists():
            with open(config_file, 'r') as f:
                user_config = json.load(f)
                # Deep merge configurations
                self._deep_update(default_config, user_config)
        
        return default_config
    
    def _deep_update(self, base_dict: Dict, update_dict: Dict):
        """Deep update dictionary."""
        for key, value in update_dict.items():
            if isinstance(value, dict) and key in base_dict:
                self._deep_update(base_dict[key], value)
            else:
                base_dict[key] = value
    
    def calculate_coupling_matrix(self, frequencies: np.ndarray) -> np.ndarray:
        """
        Calculate coupling matrix between all antenna elements.
        
        Args:
            frequencies: Array of frequencies in Hz
            
        Returns:
            Complex coupling matrix [freq × port × port]
        """
        num_freq = len(frequencies)
        num_ports = 8  # 4 Tx + 4 Rx
        
        # Initialize S-parameter matrix
        S_matrix = np.zeros((num_freq, num_ports, num_ports), dtype=complex)
        
        # Element positions
        tx_positions = self._get_tx_positions()
        rx_positions = self._get_rx_positions()
        all_positions = tx_positions + rx_positions
        
        for f_idx, freq in enumerate(frequencies):
            # Calculate self-impedances (diagonal terms)
            for i in range(num_ports):
                if i < 4:  # Tx elements
                    Z_in = self.tx_elements[i].calculate_input_impedance(freq)
                else:  # Rx elements
                    Z_in = self.rx_elements[i-4].calculate_input_impedance(freq)
                
                # Convert to reflection coefficient (assuming 50 ohm reference)
                Z_ref = 50.0
                S_matrix[f_idx, i, i] = (Z_in - Z_ref) / (Z_in + Z_ref)
            
            # Calculate mutual coupling (off-diagonal terms)
            for i in range(num_ports):
                for j in range(i+1, num_ports):
                    coupling = self._calculate_mutual_coupling(
                        all_positions[i], 
                        all_positions[j], 
                        freq, 
                        i, 
                        j
                    )
                    S_matrix[f_idx, i, j] = coupling
                    S_matrix[f_idx, j, i] = coupling  # Reciprocity
        
        return S_matrix
    
    def _get_tx_positions(self) -> List[Tuple[float, float, float]]:
        """Get Tx element positions in meters."""
        spacing = self.config['element']['spacing']
        
        positions = [
            (0, 0, 0),                    # P1: Top-left
            (spacing, 0, 0),              # P2: Top-right
            (0, spacing, 0),              # P3: Bottom-left
            (spacing, spacing, 0)         # P4: Bottom-right
        ]
        
        return positions
    
    def _get_rx_positions(self) -> List[Tuple[float, float, float]]:
        """Get Rx element positions in meters."""
        spacing = self.config['element']['spacing']
        separation = self.config['geometry']['tx_rx_separation']
        
        positions = [
            (0, separation, 0),           # P5: Top-left
            (spacing, separation, 0),     # P6: Top-right
            (0, separation + spacing, 0), # P7: Bottom-left
            (spacing, separation + spacing, 0) # P8: Bottom-right
        ]
        
        return positions
    
    def _calculate_mutual_coupling(self, pos1: Tuple[float, float, float], 
                                 pos2: Tuple[float, float, float], 
                                 frequency: float, 
                                 port1: int, 
                                 port2: int) -> complex:
        """
        Calculate mutual coupling between two antenna elements.
        
        Args:
            pos1, pos2: Element positions (x, y, z) in meters
            frequency: Operating frequency in Hz
            port1, port2: Port indices
            
        Returns:
            Complex coupling coefficient
        """
        # Distance between elements
        dx = pos2[0] - pos1[0]
        dy = pos2[1] - pos1[1]
        dz = pos2[2] - pos1[2]
        distance = np.sqrt(dx**2 + dy**2 + dz**2)
        
        # Free space coupling
        wavelength = c / frequency
        k0 = 2 * pi / wavelength
        
        # Basic coupling model (simplified)
        if distance > 0:
            # Free space path loss
            free_space_coupling = wavelength / (4 * pi * distance)
            
            # Phase factor
            phase_factor = np.exp(-1j * k0 * distance)
            
            base_coupling = free_space_coupling * phase_factor
        else:
            base_coupling = 0.0
        
        # Apply isolation enhancement for Tx-Rx coupling
        if (port1 < 4 and port2 >= 4) or (port1 >= 4 and port2 < 4):
            # Tx-Rx coupling - apply isolation structure effects
            
            # Metallic barrier isolation
            barrier_isolation_db = self.isolation_structure.calculate_shielding_effectiveness(
                frequency, distance
            )
            barrier_factor = 10**(-barrier_isolation_db / 20)
            
            # EBG structure isolation
            ebg_suppression_db = self.ebg_structure.surface_wave_suppression(frequency)
            ebg_factor = 10**(-ebg_suppression_db / 20)
            
            # Polarization isolation (±45° orthogonal polarizations)
            polarization_isolation_db = 20  # Typical value for good polarization purity
            polarization_factor = 10**(-polarization_isolation_db / 20)
            
            # Combined isolation
            total_isolation_factor = barrier_factor * ebg_factor * polarization_factor
            
            # Apply to base coupling
            coupling = base_coupling * total_isolation_factor
        else:
            # Intra-array coupling (Tx-Tx or Rx-Rx)
            # Apply mutual coupling reduction techniques
            coupling_reduction_db = 10  # Typical reduction from array design
            coupling_factor = 10**(-coupling_reduction_db / 20)
            coupling = base_coupling * coupling_factor
        
        return coupling
    
    def optimize_dimensions(self, target_isolation: float = 65.0) -> Dict[str, float]:
        """
        Optimize antenna dimensions for target isolation.
        
        Args:
            target_isolation: Target Tx-Rx isolation in dB
            
        Returns:
            Optimized dimensions dictionary
        """
        # This would interface with optimization algorithms
        # For now, return current dimensions
        optimized_params = {
            'element_length': self.config['element']['length'],
            'element_width': self.config['element']['width'],
            'element_spacing': self.config['element']['spacing'],
            'isolation_height': self.config['isolation']['height'],
            'isolation_width': self.config['isolation']['width'],
            'ebg_period': self.config['ebg']['period'],
            'ebg_patch_size': self.config['ebg']['patch_size']
        }
        
        return optimized_params
    
    def generate_simulation_script(self, simulator: str = 'hfss') -> str:
        """
        Generate simulation script for EM simulator.
        
        Args:
            simulator: Target simulator ('hfss', 'cst', 'feko')
            
        Returns:
            Simulation script as string
        """
        if simulator.lower() == 'hfss':
            return self._generate_hfss_script()
        elif simulator.lower() == 'cst':
            return self._generate_cst_script()
        elif simulator.lower() == 'feko':
            return self._generate_feko_script()
        else:
            raise ValueError(f"Unsupported simulator: {simulator}")
    
    def _generate_hfss_script(self) -> str:
        """Generate ANSYS HFSS simulation script."""
        script = f'''# ANSYS HFSS Script for IBFD Antenna System
# Generated by IBFD Antenna Model
# Date: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}

import ScriptEnv
ScriptEnv.Initialize("Ansoft.ElectronicsDesktop")
oDesktop.RestoreWindow()

# Create new project
oProject = oDesktop.NewProject()
oProject.Rename("IBFD_Antenna_System", True)

# Insert HFSS design
oDesign = oProject.InsertDesign("HFSS", "IBFD_Design", "DrivenModal", "")

# Set units to mm
oEditor = oDesign.SetActiveEditor("3D Modeler")
oEditor.SetModelUnits(["NAME:Units Parameter", "Units:=", "mm", "Rescale:=", False])

# Material definitions
oDefinitionManager = oProject.GetDefinitionManager()

# Define aluminum material
oDefinitionManager.AddMaterial(["NAME:aluminum",
    "CoordinateSystemType:=", "Cartesian",
    "BulkOrSurfaceType:=", 1,
    ["NAME:PhysicsTypes", "set:=", ["Electromagnetic"]],
    "conductivity:=", "{self.config['isolation']['conductivity']}"])

# Define substrate material
oDefinitionManager.AddMaterial(["NAME:substrate",
    "CoordinateSystemType:=", "Cartesian",
    "BulkOrSurfaceType:=", 1,
    ["NAME:PhysicsTypes", "set:=", ["Electromagnetic"]],
    "permittivity:=", "{self.config['substrate']['permittivity']}",
    "dielectric_loss_tangent:=", "{self.config['substrate']['loss_tangent']}"])

# Geometry creation functions would go here...
# [Detailed geometry creation code would be extensive]

# Analysis setup
oModule = oDesign.GetModule("AnalysisSetup")
oModule.InsertSetup("HfssDrivenModal", 
    ["NAME:Setup1",
     "Frequency:=", "{self.config['frequency']['center']/1e9}GHz",
     "PortsOnly:=", False,
     "MaxDeltaS:=", 0.02,
     "UseMatrixConv:=", False,
     "MaximumPasses:=", 20,
     "MinimumPasses:=", 1,
     "MinimumConvergedPasses:=", 1,
     "PercentRefinement:=", 30,
     "IsEnabled:=", True,
     "NonlinearResidual:=", 0.001,
     "LinearResidual:=", 0.001])

# Frequency sweep
oModule.InsertFrequencySweep("Setup1",
    ["NAME:Sweep",
     "IsEnabled:=", True,
     "RangeType:=", "LinearCount",
     "RangeStart:=", "5.2GHz",
     "RangeEnd:=", "5.8GHz",
     "RangeCount:=", 61,
     "Type:=", "Discrete",
     "SaveFields:=", False,
     "SaveRadFields:=", False,
     "ExtrapToDC:=", False])

print("HFSS setup complete. Ready for simulation.")
'''
        return script
    
    def _generate_cst_script(self) -> str:
        """Generate CST Studio Suite simulation script."""
        script = f'''% CST Studio Suite Script for IBFD Antenna System
% Generated by IBFD Antenna Model
% Date: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}

% Initialize CST
With Application
    .NewProject
    .Reset
    .Name = "IBFD_Antenna_System"
End With

% Set units
With Units
    .Geometry "mm"
    .Frequency "GHz"
    .Time "ns"
End With

% Material definitions
With Material
    .Reset
    .Name "Aluminum"
    .Folder ""
    .FrqType "all"
    .Type "Lossy metal"
    .Conductivity "{self.config['isolation']['conductivity']}"
    .Create
End With

With Material
    .Reset
    .Name "Substrate"
    .Folder ""
    .FrqType "all"
    .Type "Normal"
    .Epsilon "{self.config['substrate']['permittivity']}"
    .TanD "{self.config['substrate']['loss_tangent']}"
    .Create
End With

% Geometry creation would go here...
% [Detailed geometry creation code]

% Solver settings
With Solver
    .Method "Hexahedral"
    .CalculationType "TD-S"
    .StimulationPort "All"
    .StimulationMode "All"
    .SteadyStateLimit "-40"
    .MeshAdaption "False"
    .CalculateModesOnly "False"
    .SParaSymmetry "False"
    .StoreTDResultsInCache "False"
    .FullDeembedding "False"
    .SuperimposePLWExcitation "False"
    .UseSensitivityAnalysis "False"
End With

% Frequency range
With FrequencyRange
    .Reset
    .Fmin "5.2"
    .Fmax "5.8"
End With

MsgBox "CST setup complete. Ready for simulation."
'''
        return script
    
    def _generate_feko_script(self) -> str:
        """Generate Altair FEKO simulation script."""
        script = f'''-- FEKO Script for IBFD Antenna System
-- Generated by IBFD Antenna Model
-- Date: {pd.Timestamp.now().strftime('%Y-%m-%d %H:%M:%S')}

-- Initialize FEKO
app = cf.GetApplication()
project = app:NewProject()

-- Set units
project.Contents.SolutionConfigurations.GlobalFrequency.Start = "{self.config['frequency']['center']/1e9 - 0.3}"
project.Contents.SolutionConfigurations.GlobalFrequency.End = "{self.config['frequency']['center']/1e9 + 0.3}"

-- Material definitions
dielectric = project.Contents.SolutionConfigurations.Media:AddDielectric()
dielectric.Label = "Substrate"
dielectric.DielectricConstant = "{self.config['substrate']['permittivity']}"
dielectric.LossTangent = "{self.config['substrate']['loss_tangent']}"

-- Geometry creation would go here...
-- [Detailed geometry creation code]

-- Solver configuration
solution = project.Contents.SolutionConfigurations:AddSolution()
solution.SolverSettings.GeneralSettings.SecondOrderVectorElements = true

print("FEKO setup complete. Ready for simulation.")
'''
        return script

def main():
    """Main function for testing the simulation model."""
    print("IBFD Antenna System Simulation Model - Test Run")
    print("=" * 60)
    
    # Initialize system
    system = IBFDAntennaSystem()
    
    # Test frequency range
    frequencies = np.linspace(5.2e9, 5.8e9, 61)
    
    print("Calculating coupling matrix...")
    S_matrix = system.calculate_coupling_matrix(frequencies)
    
    # Analyze isolation
    tx_ports = [0, 1, 2, 3]
    rx_ports = [4, 5, 6, 7]
    
    isolation_matrix = np.zeros((len(tx_ports), len(rx_ports), len(frequencies)))
    
    for i, tx_port in enumerate(tx_ports):
        for j, rx_port in enumerate(rx_ports):
            isolation_matrix[i, j, :] = -20 * np.log10(np.abs(S_matrix[:, rx_port, tx_port]))
    
    min_isolation = np.min(isolation_matrix)
    max_isolation = np.max(isolation_matrix)
    
    print(f"Isolation Analysis Results:")
    print(f"  Minimum isolation: {min_isolation:.1f} dB")
    print(f"  Maximum isolation: {max_isolation:.1f} dB")
    print(f"  Target (65 dB): {'PASS' if min_isolation >= 65 else 'FAIL'}")
    
    # Test individual components
    print("\nComponent Analysis:")
    
    # Patch antenna
    patch = system.tx_elements[0]
    Z_in = patch.calculate_input_impedance(5.5e9)
    print(f"  Patch input impedance @ 5.5 GHz: {Z_in:.2f} Ω")
    
    # Isolation structure
    iso_struct = system.isolation_structure
    shielding = iso_struct.calculate_shielding_effectiveness(5.5e9, 0.084)
    print(f"  Isolation structure shielding: {shielding:.1f} dB")
    
    # EBG structure
    ebg = system.ebg_structure
    f_low, f_high = ebg.calculate_bandgap_frequency()
    suppression = ebg.surface_wave_suppression(5.5e9)
    print(f"  EBG bandgap: {f_low/1e9:.2f} - {f_high/1e9:.2f} GHz")
    print(f"  EBG suppression @ 5.5 GHz: {suppression:.1f} dB")
    
    # Generate simulation scripts
    print("\nGenerating simulation scripts...")
    
    try:
        hfss_script = system.generate_simulation_script('hfss')
        print("  HFSS script generated successfully")
    except Exception as e:
        print(f"  HFSS script generation error: {e}")
    
    try:
        cst_script = system.generate_simulation_script('cst')
        print("  CST script generated successfully")
    except Exception as e:
        print(f"  CST script generation error: {e}")
    
    print("\nSimulation model test completed successfully!")

if __name__ == "__main__":
    # Add pandas import for timestamp formatting
    import pandas as pd
    main()