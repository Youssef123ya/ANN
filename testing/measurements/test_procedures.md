# Test Procedures - IBFD Antenna System Validation

**Project**: High-Isolation In-Band Full-Duplex Antenna System  
**Document Version**: 1.0  
**Date**: September 4, 2025  
**Test Engineer**: AI Developer  

## Test Overview

This document provides comprehensive test procedures for validating the performance of the IBFD antenna system against all specified requirements. The test plan covers electromagnetic characterization, mechanical validation, and environmental testing.

---

## 1. Test Configuration and Setup

### 1.1 Test Environment Requirements

**RF Test Laboratory:**
- Anechoic chamber: Minimum 3m × 3m × 3m
- Frequency range: 1 GHz - 10 GHz capability
- Ambient temperature: 20°C ± 2°C
- Relative humidity: 45% ± 5% RH
- EMI/EMC compliance: Shielded environment

**Equipment Calibration:**
- All test equipment calibrated within 12 months
- Traceable calibration to NIST standards
- Calibration certificates on file
- Daily performance verification checks

### 1.2 Safety Requirements

- **RF Exposure**: Maximum power levels per FCC OET Bulletin 65
- **Electrical Safety**: All equipment grounded, RCD protection
- **Mechanical Safety**: Secure mounting of DUT and test fixtures
- **Personal Protective Equipment**: Safety glasses, ESD protection

---

## 2. S-Parameter Measurements

### 2.1 Test Setup - S-Parameter Characterization

**Objective**: Measure full 8×8 S-parameter matrix from 5.0 - 6.0 GHz

**Equipment Required:**
- Vector Network Analyzer: Keysight E5071C (8-port)
- RF Cables: 8× phase-matched, SMA, 1m length
- Calibration Kit: Keysight 85056K (SMA, DC-8.5GHz)
- Reference Standards: 50Ω loads, shorts, opens

**Test Configuration:**
```
DUT Ports: P1-P8 (SMA connectors)
VNA Ports: Port 1-8 connected to P1-P8 respectively
Frequency: 5.0 - 6.0 GHz, 1001 points
IF Bandwidth: 1 kHz
Power Level: -10 dBm (typical)
```

### 2.2 Calibration Procedure

**Step 1: Full 8-Port Calibration**
1. Connect calibration kit to VNA Port 1
2. Perform SOLT calibration sequence:
   - Short: Connect short to Port 1
   - Open: Connect open to Port 1  
   - Load: Connect 50Ω load to Port 1
   - Through: Connect Port 1 to Port 2 through precision through
3. Repeat for all 8 ports
4. Verify calibration with known standards
5. Save calibration file with timestamp

**Step 2: Cable Phase Matching Verification**
1. Measure phase difference between all cable pairs
2. Verify phase matching within ±5° specification
3. Document cable assignments and phase errors
4. Correct for residual phase errors in post-processing

### 2.3 Measurement Procedure

**Step 1: System Check**
1. Connect DUT to VNA using phase-matched cables
2. Verify all connections secure and properly torqued
3. Perform system check with known reference
4. Record ambient conditions (temperature, humidity)

**Step 2: S-Parameter Sweep**
1. Set frequency range: 5.0 - 6.0 GHz
2. Set number of points: 1001
3. Set IF bandwidth: 1 kHz (for low noise)
4. Set source power: -10 dBm
5. Perform full 8×8 measurement
6. Save data in Touchstone (.s8p) format

**Step 3: Data Validation**
1. Check for reasonable reflection coefficient values (|S11| < 0.5)
2. Verify reciprocity: |Sij - Sji| < 0.1 dB
3. Check isolation between Tx-Rx ports (target: >65 dB)
4. Identify any anomalous data points

### 2.4 Acceptance Criteria

| Parameter | Target | Minimum | Test Method |
|-----------|---------|---------|-------------|
| Tx-Rx Isolation | >65 dB | >60 dB | \|S21\| to \|S84\| |
| Return Loss (all ports) | >15 dB | >10 dB | \|S11\| to \|S88\| |
| VSWR (all ports) | <1.5:1 | <2:1 | Calculated from S11 |
| Mutual Coupling (intra-array) | <-20 dB | <-15 dB | Adjacent elements |

---

## 3. Radiation Pattern Measurements

### 3.1 Test Setup - Far-Field Patterns

**Objective**: Measure 3D radiation patterns for all ports at key frequencies

**Equipment Required:**
- Anechoic chamber: 3m × 3m × 3m minimum
- Positioner: Azimuth/elevation, 0.1° resolution
- RF source: Signal generator + amplifier
- Receive antenna: Standard gain horn, 5-6 GHz
- Spectrum analyzer or receiver
- Control software: Pattern measurement suite

**Test Frequencies:**
- 5.2 GHz (band edge)
- 5.5 GHz (center frequency)  
- 5.8 GHz (band edge)

### 3.2 Chamber Setup and Validation

**Step 1: Range Verification**
1. Measure chamber quiet zone: ±1 dB over 60cm sphere
2. Verify far-field criteria: R > 2D²/λ (minimum 1.5m @ 5.5 GHz)
3. Check for multipath: <-40 dB relative to direct path
4. Document chamber characteristics

**Step 2: Reference Measurements**
1. Measure reference antenna (standard gain horn)
2. Verify gain accuracy: ±0.5 dB
3. Establish measurement coordinate system
4. Set polarization reference (θ=0°, φ=90°)

### 3.3 Measurement Procedure

**Step 1: DUT Installation**
1. Mount DUT on foam positioner at chamber center
2. Align antenna coordinate system with chamber coordinates
3. Connect RF cables with appropriate cable wrapping
4. Minimize cable interactions with radiation patterns

**Step 2: Pattern Measurement Sequence**
For each port (P1-P8) and frequency:

1. **Principal Plane Cuts (E-plane and H-plane):**
   - Azimuth cut: φ = 0° to 360°, θ = 90° (1° steps)
   - Elevation cut: θ = 0° to 180°, φ = 0°, 90° (1° steps)
   
2. **Full 3D Pattern (Spherical Grid):**
   - θ: 0° to 180° (5° steps)
   - φ: 0° to 355° (5° steps)
   - Acquire both co-pol and cross-pol data

3. **Data Processing:**
   - Normalize to maximum gain
   - Calculate directivity and efficiency
   - Extract beamwidth and sidelobe levels

### 3.4 Specific Pattern Tests

**Test 3.4.1: Co-Polarization Patterns**
- Measure primary polarization component
- Calculate half-power beamwidth (HPBW)
- Determine peak gain and pointing direction
- Assess sidelobe structure

**Test 3.4.2: Cross-Polarization Patterns**
- Measure orthogonal polarization component
- Calculate cross-polarization discrimination (XPD)
- Verify XPD > 20 dB in main beam direction

**Test 3.4.3: Front-to-Back Ratio**
- Compare forward gain (θ = 90°) to backward gain (θ = 270°)
- Verify FBR > 20 dB

### 3.5 Acceptance Criteria

| Parameter | Target | Minimum | Test Method |
|-----------|---------|---------|-------------|
| Half-Power Beamwidth | 60° ± 10° | 50° - 70° | 3D pattern measurement |
| Peak Gain | >8 dBi | >6 dBi | Substitution method |
| Cross-Pol Discrimination | >25 dB | >20 dB | Co/cross-pol patterns |
| Front-to-Back Ratio | >25 dB | >20 dB | Forward/backward gain |
| Sidelobe Level | <-20 dB | <-15 dB | Peak sidelobe vs. main beam |

---

## 4. Isolation Verification Tests

### 4.1 Near-Field Coupling Assessment

**Objective**: Validate isolation mechanisms using near-field measurements

**Equipment Required:**
- Near-field scanner: 2D planar, λ/8 resolution
- Network analyzer: 2-port, calibrated
- Field probes: Electric and magnetic
- Positioning system: ±0.1mm accuracy

**Test Setup:**
1. Mount DUT horizontally with scan plane 10mm above
2. Define scan area: 80mm × 200mm (covers full antenna)
3. Scan resolution: 2mm × 2mm grid
4. Frequency: 5.5 GHz (center frequency)

### 4.2 Isolation Measurement Procedure

**Step 1: Baseline Measurement**
1. Excite Tx port P1 with 0 dBm
2. Scan electric field magnitude and phase
3. Record field distribution above antenna
4. Identify coupling paths and field leakage

**Step 2: Isolation Structure Analysis**
1. Compare fields with and without isolation barrier
2. Measure field attenuation across barrier
3. Assess EBG structure effectiveness
4. Document surface wave suppression

**Step 3: Cross-Coupling Analysis**
1. Measure coupling between all Tx-Rx port pairs
2. Create coupling matrix visualization
3. Identify dominant coupling mechanisms
4. Validate simulation predictions

### 4.3 Dynamic Range and Linearity

**Test 4.3.1: Power Handling**
- Measure isolation vs. input power: -20 dBm to +20 dBm
- Verify linear behavior (no compression)
- Check for intermodulation products

**Test 4.3.2: Frequency Response**
- Detailed isolation sweep: 5.0 - 6.0 GHz, 10 MHz steps
- Identify frequency-dependent variations
- Compare to simulation predictions

---

## 5. Environmental and Mechanical Tests

### 5.1 Temperature Cycling Test

**Objective**: Verify performance stability over temperature range

**Test Conditions:**
- Temperature range: -40°C to +65°C
- Cycling profile: 2°C/min ramp, 1-hour soak
- Number of cycles: 10 complete cycles
- Measurement points: -40°C, 0°C, +25°C, +65°C

**Measurements at Each Temperature:**
1. S-parameter sweep: 5.2 - 5.8 GHz
2. Key isolation measurements (Tx-Rx ports)
3. Return loss for all ports
4. Mechanical inspection for damage/deformation

**Acceptance Criteria:**
- Isolation variation: <±2 dB over temperature
- Return loss degradation: <3 dB
- No mechanical damage or delamination

### 5.2 Vibration Testing

**Test Standard**: MIL-STD-810G, Method 514.6

**Test Profile:**
- Frequency range: 5 - 2000 Hz
- Acceleration: 5g RMS (operational), 20g (survival)
- Duration: 30 minutes per axis (X, Y, Z)
- Monitoring: Accelerometers on DUT

**Performance Monitoring:**
- Continuous S-parameter monitoring during test
- Pre/post RF performance comparison
- Visual inspection for damage
- Connector torque verification

### 5.3 Humidity Testing

**Test Conditions:**
- Temperature: +40°C ± 2°C
- Relative humidity: 93% ± 3% RH
- Duration: 96 hours continuous
- Cycling: Optional 24-hour cycles

**Measurements:**
- Initial and final S-parameter sweeps
- Insulation resistance testing
- Visual inspection for corrosion
- Weight change measurement

---

## 6. Acceptance Testing and Sign-off

### 6.1 Final Performance Verification

**Complete System Test Sequence:**
1. **Room Temperature RF Test**
   - Full S-parameter characterization
   - Radiation pattern verification
   - Isolation confirmation

2. **Environmental Verification**
   - Temperature cycling results review
   - Vibration test results review
   - Humidity exposure results review

3. **Mechanical Inspection**
   - Dimensional verification
   - Torque check all fasteners
   - Visual inspection for damage

### 6.2 Test Documentation Requirements

**Test Report Contents:**
1. Test configuration and setup photos
2. Complete measurement data files
3. Calibration certificates and verification
4. Environmental test logs and data
5. Non-conformance reports (if any)
6. Corrective action documentation

**Data Archive:**
- Raw measurement files (.s8p, .csv formats)
- Processed data and analysis files
- Test configuration files and settings
- Calibration data and certificates
- Photos and visual documentation

### 6.3 Pass/Fail Criteria Summary

| Test Category | Critical Parameters | Pass Criteria |
|---------------|-------------------|---------------|
| **S-Parameters** | Tx-Rx Isolation | >60 dB minimum, >65 dB target |
| | Return Loss | >10 dB minimum, >15 dB target |
| **Radiation** | Peak Gain | >6 dBi minimum, >8 dBi target |
| | Beamwidth | 50°-70° acceptable, 60°±10° target |
| | XPD | >20 dB minimum, >25 dB target |
| **Environmental** | Temperature stability | ±2 dB isolation variation max |
| | Vibration survival | No degradation after test |
| **Mechanical** | Dimensional | ±0.1 mm tolerance compliance |

---

## 7. Test Schedule and Resources

### 7.1 Test Timeline (Estimated)

| Test Phase | Duration | Equipment Time | Personnel |
|------------|----------|----------------|-----------|
| S-Parameter Setup & Calibration | 0.5 days | VNA + accessories | RF Engineer |
| S-Parameter Measurements | 1.0 days | VNA + accessories | RF Engineer |
| Radiation Pattern Setup | 0.5 days | Anechoic chamber | RF Engineer + Technician |
| Pattern Measurements | 2.0 days | Anechoic chamber | RF Engineer |
| Near-Field Measurements | 1.0 days | Near-field scanner | RF Engineer |
| Environmental Testing | 7.0 days | Environmental chamber | Test Technician |
| Data Analysis & Reporting | 2.0 days | Workstation | RF Engineer |
| **Total** | **14.0 days** | | |

### 7.2 Resource Requirements

**Personnel:**
- RF Engineer (senior level): 7 days
- Test Technician: 8 days  
- Test Engineer (environmental): 2 days

**Facilities:**
- Anechoic chamber: 3 days
- Environmental chamber: 7 days
- Standard RF lab: 4 days

**Equipment Rental (if needed):**
- 8-port VNA: $500/day × 3 days = $1,500
- Near-field scanner: $800/day × 1 day = $800
- Environmental chamber: $200/day × 7 days = $1,400

---

## Appendices

### Appendix A: Test Equipment Specifications
[Detailed specifications for all required test equipment]

### Appendix B: Calibration Procedures  
[Step-by-step calibration procedures for each piece of equipment]

### Appendix C: Safety Procedures
[Detailed safety procedures and emergency contacts]

### Appendix D: Data Analysis Templates
[Standard templates and scripts for data processing]

---

*Document prepared by: IBFD Antenna Test Team*  
*Document control: TEST-IBFD-2025-001*  
*Last updated: September 4, 2025*  
*Next review: October 4, 2025*