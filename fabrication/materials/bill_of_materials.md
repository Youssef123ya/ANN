# Bill of Materials (BOM) - IBFD Antenna System

**Project**: High-Isolation In-Band Full-Duplex Antenna System  
**Document Version**: 1.0  
**Date**: September 4, 2025  
**Prepared by**: AI Developer  

## Executive Summary

This document provides a comprehensive bill of materials for the fabrication of the IBFD antenna system, including all mechanical components, electronic parts, materials, and assembly hardware required for prototype development and testing.

---

## 1. Mechanical Components

### 1.1 Main Structure Components

| Item | Description | Quantity | Material | Dimensions (mm) | Tolerance | Supplier | Est. Cost |
|------|-------------|----------|----------|----------------|-----------|----------|-----------|
| M-001 | Main Ground Plane | 1 | Aluminum 6061-T6 | 60 × 168 × 2 | ±0.1 | CNC Shop | $25.00 |
| M-002 | Isolation Barrier | 1 | Aluminum 6061-T6 | 60 × 5 × 25 | ±0.05 | CNC Shop | $15.00 |
| M-003 | Antenna Element Substrate | 2 | FR4 (εr=4.0) | 60 × 84 × 1.6 | ±0.1 | PCB Vendor | $35.00 |
| M-004 | Reflector Assembly | 1 | Aluminum 6061-T6 | 65 × 173 × 3 | ±0.1 | CNC Shop | $30.00 |
| M-005 | EBG Ground Plane | 1 | Copper on FR4 | 60 × 168 × 1.6 | ±0.05 | PCB Vendor | $40.00 |

### 1.2 Fasteners and Hardware

| Item | Description | Quantity | Material | Size | Standard | Supplier | Est. Cost |
|------|-------------|----------|----------|------|----------|----------|-----------|
| H-001 | Socket Head Cap Screws | 8 | Stainless Steel | M3 × 8mm | ISO 4762 | McMaster | $5.00 |
| H-002 | Hex Nuts | 8 | Stainless Steel | M3 | ISO 4032 | McMaster | $2.00 |
| H-003 | Flat Washers | 16 | Stainless Steel | M3 | ISO 7089 | McMaster | $3.00 |
| H-004 | Threaded Standoffs | 4 | Brass | M3 × 10mm | - | McMaster | $8.00 |
| H-005 | Assembly Screws | 12 | Stainless Steel | M2.5 × 6mm | ISO 4762 | McMaster | $4.00 |

---

## 2. Electronic Components

### 2.1 RF Connectors and Cables

| Item | Description | Quantity | Specifications | Manufacturer | Part Number | Est. Cost |
|------|-------------|----------|----------------|--------------|-------------|-----------|
| E-001 | SMA Female Connectors | 8 | 50Ω, DC-18GHz | Amphenol | 132289 | $80.00 |
| E-002 | Semi-Rigid Coax Cable | 2m | RG402, 50Ω | Times Microwave | LMR-195 | $45.00 |
| E-003 | SMA Male-Male Adapters | 4 | 50Ω, DC-18GHz | Amphenol | 132291 | $20.00 |
| E-004 | Phase-Matched Cable Set | 1 | 8-channel, 1m | Mini-Circuits | CBL-8PM-1000+ | $150.00 |

### 2.2 Antenna Elements and Feeding Networks

| Item | Description | Quantity | Specifications | Technology | Notes | Est. Cost |
|------|-------------|----------|----------------|------------|--------|-----------|
| A-001 | Tx Patch Elements (P1-P4) | 4 | 27×27mm, ±45° pol | Etched Copper | Dual-polarized | $60.00 |
| A-002 | Rx Patch Elements (P5-P8) | 4 | 27×27mm, ±45° pol | Etched Copper | Dual-polarized | $60.00 |
| A-003 | Tx Feeding Network PCB | 1 | 4-layer, 50Ω | Standard PCB | Corporate feed | $75.00 |
| A-004 | Rx Feeding Network PCB | 1 | 4-layer, 50Ω | Standard PCB | Corporate feed | $75.00 |
| A-005 | Balun Networks (±45°) | 8 | Marchand type | Integrated | For polarization | $120.00 |

### 2.3 EBG and Isolation Structures

| Item | Description | Quantity | Specifications | Pattern | Supplier | Est. Cost |
|------|-------------|----------|----------------|---------|----------|-----------|
| I-001 | Mushroom EBG Elements | 24 | 12×12mm patches | 15mm period | PCB Vendor | $85.00 |
| I-002 | Via Fence Elements | 60 | 0.5mm diameter | Plated through | PCB Vendor | $25.00 |
| I-003 | Absorber Material | 2 | RAM-5000 equiv | 2×50×10mm | Laird Tech | $45.00 |
| I-004 | Choke Structures | 4 | Quarter-wave | Integrated | Custom | $30.00 |

---

## 3. Raw Materials

### 3.1 Metals and Conductors

| Material | Grade/Type | Quantity | Dimensions | Properties | Application | Est. Cost |
|----------|------------|----------|------------|------------|-------------|-----------|
| Aluminum | 6061-T6 | 1 sheet | 200×300×5mm | σ = 3.56×10⁷ S/m | Main structure | $35.00 |
| Copper | C110 (99.9%) | 200g | Foil, 0.035mm | σ = 5.8×10⁷ S/m | RF traces | $25.00 |
| Brass | C360 | 1 rod | Ø10×100mm | Machining grade | Standoffs | $15.00 |

### 3.2 Dielectric Materials

| Material | Grade/Type | Quantity | Dimensions | Properties | Application | Est. Cost |
|----------|------------|----------|------------|------------|-------------|-----------|
| FR4 Substrate | Standard | 2 sheets | 100×200×1.6mm | εr=4.0, tanδ=0.005 | Antenna substrate | $40.00 |
| Rogers RO4350B | Low-loss | 1 sheet | 100×200×0.76mm | εr=3.48, tanδ=0.0037 | Critical RF paths | $85.00 |
| Duroid 5880 | PTFE | 1 sheet | 50×100×0.79mm | εr=2.2, tanδ=0.0009 | Low-loss sections | $120.00 |

### 3.3 Assembly Materials

| Material | Type | Quantity | Specifications | Application | Supplier | Est. Cost |
|----------|------|----------|----------------|-------------|----------|-----------|
| Conductive Epoxy | Silver-filled | 10ml | σ > 1000 S/cm | Bonding | Chemtronics | $35.00 |
| Silver Solder | 96Sn/4Ag | 50g | Melting: 221°C | RF connections | Kester | $25.00 |
| Flux Paste | No-clean | 30ml | ROL0 | Soldering aid | Kester | $15.00 |
| Thermal Interface | Silicone pad | 2 sheets | 50×50×1mm | Heat management | Bergquist | $20.00 |

---

## 4. Test Equipment and Consumables

### 4.1 Measurement Equipment Requirements

| Equipment | Specification | Quantity | Rental/Purchase | Notes | Est. Cost |
|-----------|---------------|----------|-----------------|-------|-----------|
| Vector Network Analyzer | 8-port, DC-8.5GHz | 1 | Rental | Keysight E5071C | $500/week |
| RF Cables (test) | Phase-matched set | 1 | Purchase | 8×1m, SMA | $200.00 |
| Calibration Kit | SMA, DC-8.5GHz | 1 | Purchase | Full 2-port | $350.00 |
| Near-field Scanner | 2D planar | 1 | Rental | For pattern meas. | $800/week |

### 4.2 Fabrication Consumables

| Item | Type | Quantity | Application | Supplier | Est. Cost |
|------|------|----------|-------------|----------|-----------|
| Cutting Fluid | Synthetic | 1L | CNC machining | McMaster | $25.00 |
| Isopropyl Alcohol | 99% pure | 1L | Cleaning | Fisher Sci | $15.00 |
| Lint-free Wipes | Cleanroom grade | 1 box | Surface prep | Texwipe | $20.00 |
| Masking Tape | Kapton | 1 roll | Process protection | 3M | $18.00 |

---

## 5. Cost Summary

### 5.1 Component Categories

| Category | Subtotal | Percentage |
|----------|----------|------------|
| Mechanical Components | $115.00 | 9.4% |
| Fasteners & Hardware | $22.00 | 1.8% |
| RF Components & Connectors | $295.00 | 24.1% |
| Antenna Elements & Networks | $390.00 | 31.9% |
| Materials (Raw) | $320.00 | 26.2% |
| Assembly & Consumables | $80.00 | 6.5% |

### 5.2 Total Project Cost Estimate

| Cost Element | Amount | Notes |
|-------------|---------|--------|
| **Materials & Components** | **$1,222.00** | Direct materials |
| Engineering Design (40h) | $4,000.00 | At $100/hour |
| Fabrication Labor (20h) | $1,000.00 | At $50/hour |
| Testing & Validation (16h) | $1,600.00 | At $100/hour |
| Equipment Rental | $1,300.00 | 1 week VNA + scanner |
| Contingency (15%) | $1,368.30 | Risk mitigation |
| **TOTAL PROJECT COST** | **$10,490.30** | Complete prototype |

---

## 6. Procurement Timeline

### 6.1 Lead Times and Critical Path

| Item Category | Lead Time | Critical Path | Ordering Priority |
|---------------|-----------|---------------|-------------------|
| Standard PCBs | 5-10 days | Yes | High |
| CNC Machined Parts | 7-14 days | Yes | High |
| RF Connectors | 2-5 days | No | Medium |
| Specialized Substrates | 10-21 days | Yes | High |
| Standard Hardware | 1-3 days | No | Low |
| Test Equipment | 3-7 days | No | Medium |

### 6.2 Procurement Schedule

**Week 1-2: Design Finalization and Ordering**
- Finalize PCB designs and submit for fabrication
- Order specialized substrates and materials  
- Submit CNC machining requests

**Week 3-4: Component Arrival and Prep**
- Receive and inspect PCBs and machined parts
- Order standard components and consumables
- Prepare assembly workspace and tooling

**Week 5-6: Assembly and Integration**
- Mechanical assembly of main structure
- PCB population and RF integration  
- Initial connectivity and continuity testing

---

## 7. Quality Control and Inspection

### 7.1 Incoming Inspection Requirements

| Component Type | Inspection Method | Acceptance Criteria | Documentation |
|----------------|-------------------|---------------------|----------------|
| CNC Parts | CMM measurement | ±0.1mm tolerance | Inspection report |
| PCBs | Visual + electrical | IPC-A-600 Class 2 | Test coupon data |
| RF Connectors | Impedance test | 50Ω ±2Ω, VSWR <1.2 | Calibrated measurement |
| Materials | Certificate analysis | Datasheet compliance | COC/COA |

### 7.2 Assembly Quality Standards

- **Cleanliness**: Class 100 cleanroom practices for RF assembly
- **Torque Specifications**: All fasteners per manufacturer specs
- **Solder Joint Quality**: IPC-A-610 Class 2 minimum
- **Cable Management**: Minimum bend radius, strain relief
- **Documentation**: Complete assembly traveler with sign-offs

---

## 8. Vendor Information

### 8.1 Primary Suppliers

**PCB Fabrication:**
- Advanced Circuits (www.4pcb.com)
- Contact: sales@4pcb.com, (719) 448-5800
- Capabilities: 4-layer, controlled impedance, 5-day turnaround

**CNC Machining:**
- Protolabs (www.protolabs.com)  
- Contact: (877) 479-3680
- Capabilities: Aluminum, ±0.05mm tolerance, 3-day turnaround

**RF Components:**
- Digi-Key Electronics (www.digikey.com)
- Mouser Electronics (www.mouser.com)
- Mini-Circuits (www.minicircuits.com)

**Specialized Materials:**
- Rogers Corporation (www.rogerscorp.com)
- Laird Performance Materials (www.lairdtech.com)
- Taconic (www.taconic-add.com)

### 8.2 Alternate Suppliers

Backup suppliers identified for each critical component category to ensure supply chain resilience and competitive pricing options.

---

## 9. Shipping and Handling

### 9.1 Packaging Requirements

- **ESD Protection**: All RF components in anti-static packaging
- **Fragile Items**: Double-boxed with appropriate cushioning  
- **Chemical Restrictions**: Proper labeling and MSDS for chemicals
- **International**: Customs documentation if applicable

### 9.2 Delivery Coordination

- **Staging Area**: Climate-controlled receiving area
- **Inventory Management**: Check-in system with serial numbers
- **Storage**: Appropriate environmental controls for sensitive materials
- **Security**: Restricted access for high-value components

---

*Document prepared by: IBFD Antenna Development Team*  
*Document control: BOM-IBFD-2025-001*  
*Last updated: September 4, 2025*  
*Next review: October 4, 2025*