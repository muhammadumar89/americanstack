Canonical: https://americanstack.ai/ontology/energy-and-mining/

Ontology for 

# Energy and Mining 

Pipelines and tailings watched as living objects, with the evidence kept beside every reading. Request a trial See Aineko work 

Built on open reference designs for American industry 

Do not start from an empty page. Start from a published reference design for your industry. 

Each design is written so that an American operator can take it in house, build the ontology with its own engineers and run it on open weight models of United States origin that it holds. 2 reference designs 29 objects modelled 25 typed links between them 12 sources of record read §01 Reference design 

## Pipeline Integrity Watch 

Pipeline Integrity Watch: Leak Detection, Fleet Health and Security Directive Evidence for Every Station. 

14 objects · United States · DOI 10.5281/zenodo.23556374 Read the full design 

site 

### Compressor Station 

Source: CMMS 

- Station number 

- State 

- RTU and PLC generations 

- Backhaul type (leased line, licensed radio, intermittent cellular) 

- Hazardous area classification reference 

- carries → Pipeline Segment 

- hosts → OT Device 

- classified by → Hazardous Area Classification 

- runs → Compressor Unit 

site 

### Meter Station 

Source: Historian 

- Station ID 

- Set pressure 

- Meter run 

- Remote telemetry type 

- on segment → Pipeline Segment 

- reports via → Remote Access Session 

asset 

### Pipeline Segment 

- Segment ID 

- Maximum allowable operating pressure (MAOP) 

- Diameter and wall thickness 

- Class location 

- Inline inspection assessment date 

- High-consequence-area flag 

asset 

### Compressor Unit 

- Unit ID 

- Type (gas turbine, reciprocating engine) 

- Running hours 

- Last overhaul date 

- Vibration and temperature points 

- Mean time between failures 

- opens → Work Order 

asset 

### OT Device 

- Device class (RTU, PLC, gateway, engineering workstation) 

- Vendor and firmware version 

- Address 

- Approved logic fingerprint 

- Last-seen time 

actor 

### Pipeline Controller 

- Shift 

- Qualification 

- Roles in normal, abnormal and emergency conditions 

event 

### Alarm 

Source: Alarm and event stream 

- Tag 

- Setpoint 

- Priority 

- sourced from → Historian 

- escalates to → Leak or Abnormal Operation Event 

event 

### Leak or Abnormal Operation Event 

- Detection method 

- Estimated rate and location 

- CPM alarm record 

- Confirming controller 

- Work order 

- Regulatory report reference Detected Under investigation Confirmed Cleared as non-leak Repaired 

- confirmed by → Pipeline Controller 

- closes with → Work Order 

event 

### Remote Access Session 

- User 

- Origin 

- Window start 

- logged by → OT Device 

record 

### Work Order 

Source: CMMS 

- Work order number 

- Unit or segment 

- Raised by (model or person) 

- Owner 

- Due date 

- held in → CMMS 

record 

### Security Directive Control 

- Directive series and clause 

- Owner 

- Gap statement 

system 

### Historian 

- Retention (one second data for 30 days) 

- Tag count 

system 

### CMMS 

- API endpoint and authentication 

- Equipment master 

document 

### Hazardous Area Classification 

- Station 

- Zone or division §02 Reference design 

## Tailings storage facility monitoring 

Industrial AI Reference Architecture for Tailings Storage Facility Monitoring in the United States. 

15 objects · United States · DOI 10.5281/zenodo.24048569 Read the full design 

asset 

### Embankment Section 

Source: The engineer of record's reports and drawings 

- Section ID 

- Raise stage 

- Crest elevation 

- Beach length 

- Consequence classification 

- raised through → Raise 

event 

### Raise 

Source: The deposition and raise plans 

- Raise number 

- Construction method 

- Date range 

asset 

### Instrument 

Source: The instrumentation data logger network and its historian 

- Tag 

- Type 

- Installation date Commissioned Degraded Offline Retired 

measure 

### Reading 

Source: The instrumentation data logger network and its historian 

- Timestamp 

- Value 

- Unit 

- taken by → Instrument 

record 

### Trigger Level 

Source: The trigger action response plan with its thresholds 

- Parameter 

- Level 

- TARP action set 

event 

### Trigger 

Source: The trigger action response plan with its thresholds 

- Instrument 

- Level crossed 

- Time 

- fires on → Instrument 

- explained by → Pattern Draft 

- confirmed by → Engineer of Record 

record 

### Inspection Observation 

Source: The daily inspection app 

- Date 

- Observer 

- Section 

- recorded on → Embankment Section 

event 

### Deposition Event 

Source: The deposition and raise plans 

- Date 

- Cell or section 

- Volume 

measure 

### Pond Level 

Source: The instrumentation data logger network and its historian 

- Elevation 

- Freeboard 

- Timestamp 

document 

### Radar Survey 

Source: The satellite radar deformation reports 

- Survey date 

- Coverage 

- Deformation map 

- covers → Embankment Section 

record 

### Pattern Draft 

Source: The agents and memory service (a drafted record, not a system of record) 

- Trigger 

- Neighbouring readings cited Drafted Confirmed Rejected 

- drafted for → Trigger 

- cites → Trigger Level 

- cites → Deposition Event 

record 

### Response Draft 

Source: The agents and memory service (a drafted record, not a system of record) 

- TARP actions 

- Inspections to add 

- EOR notice 

document 

### Regulator Submission 

Source: The regulator's correspondence 

- Due date 

- Period covered Filed 

- approved by → Engineer of Record 

actor 

### Engineer of Record 

- Firm 

- Written agreement 

- Review cadence 

system 

### Water Balance Model 

Source: The water balance model 

- Inflows 

- Outflows 

- forecasts → Pond Level §03 Systems of record 

## It reads the systems you already run. 

The ontology is a projection of your systems of record, never another copy. The records stay in those systems, under your control. These are the sources the designs above read from. CMMS Historian Alarm and event stream The engineer of record's reports and drawings The deposition and raise plans The instrumentation data logger network and its historian The trigger action response plan with its thresholds The daily inspection app The satellite radar deformation reports The agents and memory service (a drafted record, not a system of record) The regulator's correspondence The water balance model §04 Other industries 

## An ontology for every industry that runs America. Ontology for 

### Power and Utilities → Ontology for 

### Water → Ontology for 

### Ports and Logistics → Ontology for 

### Rail → Ontology for 

### Aerospace and Defense → Ontology for 

### Advanced Manufacturing → 

Start here 

## Build your energy and mining ontology in house. 

Your engineers build it. Your organization owns it. It runs on models you hold. Request a trial See Aineko work
