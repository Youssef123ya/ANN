# Mechanical Specifications - IBFD Antenna System

**Project**: High-Isolation In-Band Full-Duplex Antenna System  
**Drawing Package**: MECH-IBFD-2025-001  
**Document Version**: 1.0  
**Date**: September 4, 2025  
**Designer**: AI Developer  

## Drawing Package Overview

This document provides comprehensive mechanical specifications, dimensional requirements, and manufacturing guidelines for the IBFD antenna system. All dimensions are in millimeters unless otherwise specified.

---

## 1. Assembly Overview

### 1.1 System Configuration

**Overall Dimensions:**
- Length (Y-axis): 168.0 ± 0.1 mm
- Width (X-axis): 60.0 ± 0.1 mm  
- Height (Z-axis): 27.0 ± 0.1 mm (maximum)

**Coordinate System:**
- Origin: Bottom-left corner of ground plane
- X-axis: Width direction (60mm dimension)
- Y-axis: Length direction (168mm dimension)  
- Z-axis: Height direction (vertical, 0 at ground plane)

**Assembly Structure:**
```
Level 4: RF Connectors (Z = 25-27mm)
Level 3: Antenna Elements (Z = 15-18mm)
Level 2: Isolation Barrier (Z = 2-27mm) 
Level 1: EBG Structure (Z = 0-4mm)
Level 0: Ground Plane (Z = 0mm)
```

### 1.2 Material Specifications

| Component | Material | Grade | Properties | Standard |
|-----------|----------|--------|------------|----------|
| Ground Plane | Aluminum | 6061-T6 | σ = 3.56×10⁷ S/m | ASTM B209 |
| Isolation Barrier | Aluminum | 6061-T6 | σ = 3.56×10⁷ S/m | ASTM B209 |
| Substrate | FR4 | Standard | εᵣ = 4.0, tan δ = 0.005 | IPC-4101 |
| Copper Traces | Copper | C110 | σ = 5.8×10⁷ S/m, 35μm | IPC-2221 |

---

## 2. Ground Plane Assembly (Part GP-001)

### 2.1 Main Ground Plane

**Material**: Aluminum 6061-T6  
**Finish**: Anodized, Type II, natural color  
**Thickness**: 2.0 ± 0.1 mm  

**Critical Dimensions:**
```
Length: 168.0 ± 0.1 mm
Width:  60.0 ± 0.1 mm
Thickness: 2.0 ± 0.1 mm

Corner Radius: 2.0 mm (all corners)
Surface Roughness: Ra < 1.6 μm
Flatness: 0.05 mm over full surface
```

### 2.2 Mounting Hole Pattern

**Hole Specifications:**
- Quantity: 4 holes for main assembly
- Size: Ø3.2 +0.1/-0.0 mm (clearance for M3 screws)
- Depth: Through holes
- Countersink: 120° × Ø6.5 mm (for flush mounting)

**Hole Locations (from origin):**
```
Hole 1: X = 5.0, Y = 10.0
Hole 2: X = 55.0, Y = 10.0  
Hole 3: X = 5.0, Y = 158.0
Hole 4: X = 55.0, Y = 158.0
```

**Tolerances:**
- Position tolerance: ± 0.05 mm
- Hole size tolerance: +0.1/-0.0 mm
- Perpendicularity: 0.1 mm

### 2.3 Connector Cutouts

**SMA Connector Holes:**
- Quantity: 8 holes
- Size: Ø9.0 +0.1/-0.0 mm
- Position accuracy: ± 0.02 mm
- Edge distance: Minimum 4.5 mm

**Connector Positions:**
```
Tx Array (P1-P4):
P1: X = 13.5, Y = 27.0    (+45° polarization)
P2: X = 46.5, Y = 27.0    (-45° polarization)  
P3: X = 13.5, Y = 81.0    (+45° polarization)
P4: X = 46.5, Y = 81.0    (-45° polarization)

Rx Array (P5-P8):  
P5: X = 13.5, Y = 111.0   (+45° polarization)
P6: X = 46.5, Y = 111.0   (-45° polarization)
P7: X = 13.5, Y = 165.0   (+45° polarization)  
P8: X = 46.5, Y = 165.0   (-45° polarization)
```

---

## 3. Isolation Barrier Assembly (Part IB-001)

### 3.1 Primary Barrier Structure

**Material**: Aluminum 6061-T6  
**Finish**: Anodized, Type II, natural color  
**Configuration**: Vertical wall with mounting tabs  

**Main Barrier Dimensions:**
```
Height: 25.0 ± 0.1 mm
Length: 60.0 ± 0.1 mm  
Thickness: 5.0 ± 0.1 mm
Base Width: 8.0 mm (mounting flange)
```

**Position (from ground plane origin):**
```
X-position: 27.5 mm (centered in 60mm width)
Y-position: 84.0 mm (between Tx and Rx arrays)
Z-position: 2.0 mm (above ground plane)
```

### 3.2 Mounting Configuration

**Mounting Tabs:**
- Quantity: 4 tabs (2 per side)
- Size: 8.0 × 5.0 × 2.0 mm
- Mounting holes: Ø2.5 +0.1/-0.0 mm
- Material: Same as barrier (Aluminum 6061-T6)

**Tab Positions:**
```
Tab 1: X = 22.5, Y = 79.0
Tab 2: X = 37.5, Y = 79.0
Tab 3: X = 22.5, Y = 89.0  
Tab 4: X = 37.5, Y = 89.0
```

### 3.3 Surface Features

**EBG Integration Grooves:**
- Quantity: 4 grooves on each face
- Size: 1.0 × 1.0 mm cross-section
- Depth: 0.5 mm
- Spacing: 12.0 mm center-to-center
- Purpose: EBG structure integration

**Surface Finish:**
- Ra < 0.8 μm (electrical contact surfaces)
- Ra < 1.6 μm (non-critical surfaces)
- Anodized finish for corrosion protection

---

## 4. Antenna Element Substrates (Parts AS-TX, AS-RX)

### 4.1 Transmit Array Substrate (AS-TX)

**Material**: FR4 Standard Grade  
**Layer Stack-up**: 4-layer PCB  
**Overall Thickness**: 1.6 ± 0.1 mm  

**Substrate Dimensions:**
```
Length: 84.0 ± 0.1 mm
Width: 60.0 ± 0.1 mm
Thickness: 1.6 ± 0.1 mm

Element Spacing: 54.0 ± 0.05 mm (center-to-center)
Element Size: 27.0 ± 0.02 mm square
```

### 4.2 PCB Layer Stackup

**Layer 1 (Top)**: Antenna Elements
- Copper weight: 1 oz (35 μm)
- Trace width: 2.8 mm (50Ω impedance)
- Minimum trace spacing: 0.1 mm

**Layer 2**: Ground Plane  
- Copper weight: 1 oz (35 μm)
- Coverage: 95% minimum
- Via fencing around elements

**Layer 3**: Power Distribution
- Copper weight: 0.5 oz (17.5 μm)  
- Trace width: 1.0 mm (power traces)
- Clearance to ground: 0.15 mm

**Layer 4 (Bottom)**: Signal Routing
- Copper weight: 1 oz (35 μm)
- Trace width: 0.2 mm (signal traces)
- Via size: 0.2 mm drill, 0.4 mm pad

### 4.3 Via Specifications

**Through Vias:**
- Drill size: 0.2 ± 0.05 mm
- Pad size: 0.4 mm diameter
- Plating: Copper, 25 μm minimum
- Aspect ratio: <8:1

**Via Fencing (Isolation):**
- Via spacing: 0.5 mm center-to-center
- Fence width: 2.0 mm
- Location: Around each antenna element
- Purpose: Minimize coupling between elements

---

## 5. Antenna Element Geometry

### 5.1 Patch Antenna Elements

**Element Type**: Square microstrip patch  
**Polarization**: Dual linear (±45°)  
**Feeding**: Corner-fed for circular symmetry  

**Patch Dimensions:**
```
Length: 27.0 ± 0.02 mm
Width: 27.0 ± 0.02 mm  
Thickness: 0.035 mm (1 oz copper)
Corner truncation: 2.0 mm × 2.0 mm (for polarization)
```

### 5.2 Feed Point Locations

**Dual-Feed Configuration:**
Each element has two feed points for ±45° polarizations

**Feed Point Coordinates (relative to patch center):**
```
+45° Feed: X = +8.5 mm, Y = +8.5 mm
-45° Feed: X = -8.5 mm, Y = +8.5 mm

Feed probe diameter: 1.3 mm (SMA pin size)
Probe insertion depth: 1.2 mm into substrate
```

### 5.3 Impedance Matching

**Target Impedance**: 50Ω ± 2Ω  
**Matching Method**: Probe position optimization  
**Bandwidth**: >10% (500 MHz minimum at 5.5 GHz)  

**Matching Network (per element):**
- Type: L-section or stub matching
- Components: Integrated in PCB traces
- Tolerance: ±5% on reactive components

---

## 6. EBG Structure Specifications

### 6.1 Mushroom-Type EBG Elements

**Element Configuration**: Square patches with via connections  
**Array Layout**: Rectangular grid pattern  
**Target Frequency**: 5.5 GHz bandgap center  

**EBG Dimensions:**
```
Patch size: 12.0 ± 0.02 mm square
Period: 15.0 ± 0.05 mm center-to-center
Gap width: 1.0 ± 0.02 mm between patches
Via diameter: 0.5 ± 0.05 mm
```

### 6.2 EBG Array Layout

**Array Configuration:**
- Total elements: 24 (4 × 6 grid)
- Coverage area: 60 × 90 mm
- Position: Centered on ground plane

**Element Positions (EBG grid origin at X=7.5, Y=39):**
```
Row 1 (Y=39): X = 7.5, 22.5, 37.5, 52.5
Row 2 (Y=54): X = 7.5, 22.5, 37.5, 52.5  
Row 3 (Y=69): X = 7.5, 22.5, 37.5, 52.5
Row 4 (Y=84): [Gap for isolation barrier]
Row 5 (Y=99): X = 7.5, 22.5, 37.5, 52.5
Row 6 (Y=114): X = 7.5, 22.5, 37.5, 52.5
Row 7 (Y=129): X = 7.5, 22.5, 37.5, 52.5
```

### 6.3 Via Connection Specifications

**Via Properties:**
- Diameter: 0.5 mm drill, 0.8 mm pad
- Plating: Copper, 25 μm minimum
- Connection: Top patch to ground plane
- Tolerance: ±0.02 mm position accuracy

---

## 7. Assembly and Integration

### 7.1 Assembly Sequence

**Step 1: Ground Plane Preparation**
1. Machine ground plane to specifications
2. Drill and tap mounting holes
3. Apply anodized finish
4. Final dimensional inspection

**Step 2: EBG Structure Integration**  
1. Fabricate EBG PCB substrate
2. Populate via connections
3. Mount to ground plane with conductive adhesive
4. Electrical continuity verification

**Step 3: Isolation Barrier Installation**
1. Machine isolation barrier components
2. Apply finish and surface treatment
3. Mount to ground plane using specified fasteners
4. Verify position and alignment

**Step 4: Antenna Substrate Assembly**
1. Fabricate antenna PCBs (Tx and Rx)
2. Populate with patch elements and feed networks
3. Mount substrates to ground plane assembly
4. Install SMA connectors

**Step 5: Final Assembly**
1. Complete all RF connections
2. Apply torque specifications to all fasteners
3. Final dimensional and electrical inspection
4. Performance verification testing

### 7.2 Critical Assembly Tolerances

**Position Tolerances:**
- Antenna element position: ±0.05 mm
- Isolation barrier position: ±0.1 mm
- Connector alignment: ±0.02 mm
- Ground plane flatness: 0.05 mm

**Electrical Tolerances:**
- Ground continuity: <10 mΩ resistance
- Isolation barrier contact: <5 mΩ resistance  
- Connector VSWR: <1.2:1 at 5.5 GHz
- Inter-element isolation: >20 dB (adjacent)

---

## 8. Quality Control and Inspection

### 8.1 Inspection Requirements

**Incoming Material Inspection:**
- Dimensional verification per drawings
- Material certification review
- Surface finish verification
- Electrical property validation

**In-Process Inspection:**
- Machining dimensional checks (100% critical dimensions)
- PCB fabrication coupon testing
- Assembly fit-up verification
- Intermediate electrical testing

**Final Inspection:**
- Complete dimensional inspection
- RF performance verification
- Mechanical assembly validation
- Documentation package completion

### 8.2 Measurement Equipment

**Dimensional Measurement:**
- CMM accuracy: ±0.005 mm
- Surface roughness: Contact profilometer
- Flatness measurement: Precision surface plate
- Go/No-go gauges: Custom fabricated

**Electrical Test:**
- Network analyzer: Calibrated to ±0.1 dB
- Impedance analyzer: 1 MHz - 1 GHz range  
- Ohmmeter: 4-wire measurement capability
- RF connectors: Precision test cables

---

## 9. Manufacturing Notes

### 9.1 Machining Guidelines

**CNC Machining:**
- Tool selection: Carbide end mills for aluminum
- Cutting speeds: Per material manufacturer specs
- Surface finish: Maintain Ra specifications
- Deburring: All edges, especially RF surfaces

**Critical Machining Operations:**
- Ground plane flatness: Face milling operation
- Hole drilling: Carbide twist drills, pecking cycle
- Connector holes: Reaming to final size
- Threading: Tap drill size per ANSI B1.1

### 9.2 PCB Manufacturing Guidelines  

**PCB Fabrication:**
- IPC Class: Class 2 (standard commercial)
- Impedance control: ±10% of target
- Via plating: IPC-6012 requirements
- Solder mask: Green, standard thickness

**Special Requirements:**
- Controlled impedance traces: 50Ω ±5%
- Via in pad: Plugged and planarized
- Edge plating: All board edges
- Test coupons: Impedance and via quality

### 9.3 Assembly Guidelines

**Fastener Installation:**
- Torque specifications: Per manufacturer data
- Thread locking: Medium strength (Loctite 243)
- Washer usage: As specified in assembly drawings
- Installation sequence: Per assembly procedures

**RF Connection Guidelines:**
- Connector torque: 8 in-lb (SMA connectors)
- Mating sequence: Hand-tight plus 1/6 turn
- Cable management: Minimum bend radius 10×diameter
- ESD protection: Throughout assembly process

---

## Appendices

### Appendix A: Detailed Manufacturing Drawings
[Complete set of fabrication drawings with GD&T annotations]

### Appendix B: Material Certificates  
[Material specifications and supplier certifications]

### Appendix C: Tool Lists and Fixtures
[Specialized tooling requirements and fixture designs]

### Appendix D: Quality Control Checklists
[Detailed inspection procedures and acceptance criteria]

---

*Document prepared by: IBFD Antenna Mechanical Design Team*  
*Drawing package: MECH-IBFD-2025-001*  
*Last updated: September 4, 2025*  
*Next review: October 4, 2025*