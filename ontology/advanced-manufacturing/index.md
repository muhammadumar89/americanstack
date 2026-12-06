Canonical: https://americanstack.ai/ontology/advanced-manufacturing/

Ontology for 

# Advanced Manufacturing 

Wafers, tools and test cycles on one model, from the inspection run to the corrective action. Request a trial See Aineko work 

Built on open reference designs for American industry 

Do not start from an empty page. Start from a published reference design for your industry. 

Each design is written so that an American operator can take it in house, build the ontology with its own engineers and run it on open weight models of United States origin that it holds. 2 reference designs 31 objects modelled 25 typed links between them 8 sources of record read §01 Reference design 

## Wafer defect inspection 

Physical AI System Design for Wafer Defect Inspection in the United States. 

16 objects · United States · DOI 10.5281/zenodo.23889770 Read the full design 

material 

### Wafer 

Source: The manufacturing execution system 

- Wafer ID 

- Lot membership 

- Slot 

- Current process step 

- belongs to → Lot 

- carries → Wafer map signature 

material 

### Lot 

Source: The manufacturing execution system 

- Lot ID 

- Product 

- Route 

event 

### Process step 

Source: The manufacturing execution system 

- Step ID 

- Module 

- Sequence number 

asset 

### Tool 

Source: The manufacturing execution system 

- Tool ID 

- Tool type 

- Bay 

asset 

### Chamber 

Source: The equipment data collection system 

- Chamber ID 

- Tool ID 

- Running hours since PM 

- sits in → Tool 

record 

### Recipe 

Source: The manufacturing execution system 

- Recipe ID 

- Step 

- Revision 

event 

### Inspection run 

Source: The inspection tools' own defect databases 

- Run ID 

- Tool 

- Wafer 

- runs on → Tool 

- inspects → Wafer 

- follows → Recipe 

event 

### Defect 

Source: The inspection tools' own defect databases 

- Defect ID 

- Wafer 

- Coordinates 

- found on → Wafer 

- classified as → Defect class 

- confirmed by → Defect review engineer 

record 

### Defect class 

Source: The yield management system 

- Class name 

- Definition 

- Signature examples 

measure 

### Wafer map signature 

Source: The yield management system 

- Signature ID 

- Pattern type 

- measured on → Wafer 

event 

### Excursion 

Source: The yield management system 

- Excursion ID 

- Signature 

- Onset time 

record 

### Hold 

Source: The manufacturing execution system 

- Hold ID 

- Lot 

- Reason 

- holds back → Lot 

record 

### Corrective action 

Source: The yield management system 

- Action ID 

- Cause 

- Owner 

actor 

### Defect review engineer 

- Name 

- Approvals held 

actor 

### Yield engineer 

- Name 

- Approvals held 

- Hold approvals 

- approves → Hold 

actor 

### Process owner 

- Name 

- Module 

- Disposition approvals §02 Reference design 

## Pit Camera Watch 

Pit Camera Watch: An On-Premises Camera Monitoring System for Every Turn, Crossing and Pit Entry on the Test Site. 

15 objects · United States · DOI 10.5281/zenodo.23296077 Read the full design 

site 

### Test Site 

- Turn count 

- Pit access 

- Area 

- Posted speed 

- staffed by → Booth Operator 

- assessed by → Power and Fiber Assessment Package 

asset 

### Camera Pole 

Source: The recorder's configuration under site change control 

- Pole number 

- Voltage class (277/120/24 V) 

- Fiber strand 

asset 

### Camera Head 

Source: The recorder's configuration under site change control 

- ONVIF profile 

- Resolution 

- Mount height Streaming Degraded Offline 

- mounts on → Camera Pole 

- observes → Vehicle Under Test 

- streams over → Underground Fiber Run 

asset 

### Underground Fiber Run 

Source: The recorder's configuration under site change control 

- Strand count 

- NEMA box rating 

- FODP port Installed Tested Damaged Repaired 

- terminates at → Recorder Server 

asset 

### Safety Gate 

Source: The recorder's configuration under site change control 

- Gate id 

- Reaction lag 

- Drop button 

- operated by → Gate Officer 

asset 

### Operator Booth Display 

Source: The recorder's configuration under site change control 

- Display id 

- Layout 

- Assigned views 

system 

### Recorder Server 

Source: The recorder's configuration under site change control 

- Role (primary/failover) 

- HDD 

record 

### 30-Day Footage Archive 

Source: The recorder's configuration under site change control 

- Retention days 

- Role-over rule 

- Export log 

record 

### Incident/Accident Record 

Source: The recorder's configuration under site change control 

- Date 

- Cameras cited 

- Exported clips 

- reviewed by → Safety Office Reviewer 

- cites → Safety Gate 

- links to → 30-Day Footage Archive 

person 

### Booth Operator 

Source: The operator's identity policy 

- Shift 

- Certification 

- Booth position 

- assigned to → Operator Booth Display 

person 

### Gate Officer 

Source: The operator's identity policy 

- Gate assignment 

- Drop authority 

person 

### Safety Office Reviewer 

Source: The operator's identity policy 

- Download authority 

- Review queue 

asset 

### Vehicle Under Test 

Source: The operator's test schedule 

- Vehicle type 

- Test program 

- runs within → Test Cycle 

event 

### Test Cycle 

Source: The operator's test schedule 

- Start time 

- Route 

- Turns exercised Planned Running Aborted Complete 

- recorded in → 30-Day Footage Archive 

document 

### Power and Fiber Assessment Package 

Source: The power and fiber works assessment process, read only 

- Power loads per pole 

- Fiber §03 Systems of record 

## It reads the systems you already run. 

The ontology is a projection of your systems of record, never another copy. The records stay in those systems, under your control. These are the sources the designs above read from. The manufacturing execution system The equipment data collection system The inspection tools' own defect databases The yield management system The recorder's configuration under site change control The operator's identity policy The operator's test schedule The power and fiber works assessment process, read only §04 Other industries 

## An ontology for every industry that runs America. Ontology for 

### Power and Utilities → Ontology for 

### Water → Ontology for 

### Ports and Logistics → Ontology for 

### Rail → Ontology for 

### Aerospace and Defense → Ontology for 

### Energy and Mining → 

Start here 

## Build your advanced manufacturing ontology in house. 

Your engineers build it. Your organization owns it. It runs on models you hold. Request a trial See Aineko work
