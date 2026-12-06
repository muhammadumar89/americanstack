Canonical: https://americanstack.ai/ontology/aerospace-and-defense/

Ontology for 

# Aerospace and Defense 

The hangar, the engine shop and the depot traced from the work order to the part lot. Request a trial See Aineko work 

Built on open reference designs for American industry 

Do not start from an empty page. Start from a published reference design for your industry. 

Each design is written so that an American operator can take it in house, build the ontology with its own engineers and run it on open weight models of United States origin that it holds. 3 reference designs 43 objects modelled 43 typed links between them 16 sources of record read §01 Reference design 

## Hangar Form Cell 

Hangar Form Cell: Dieless Robotic Sheet Metal From CAD to Certified Part Without Vendor Cloud. 

14 objects · United States · DOI 10.5281/zenodo.23308095 Read the full design 

asset 

### Formed structural part 

- Part number 

- Serial number 

- Alloy and temper 

- Sheet thickness 

- As-built deviation to CAD 

- Formability verdict Blank staged Forming In-process scan Final scan Conforming Nonconforming MRB dispositioned 

- formed from → Sheet blank 

- formed in → Dieless cell 

- defined by → Part CAD model 

- judged by → Formability analysis 

- verified by → In-process metrology scan 

- traced by → Force trace 

- ordered under → Work order 

asset 

### Sheet blank 

- Alloy 

- Temper 

- Thickness 

- Mill certificate reference 

- Lot number 

asset 

### Dieless cell 

- Work envelope X/Y/Z 

- Cell id 

- Power feed 

- Enclosure state 

asset 

### Robot arm 

- Axis count 

- Reach 

- Payload 

- Calibration state 

- Encoder health 

- housed in → Dieless cell 

asset 

### Forming stylus 

- Stylus type 

- Wear count 

- Last assignment 

- mounted on → Robot arm 

record 

### Toolpath program 

- CAD revision 

- Toolpath version 

- Springback compensation passes Draft Released 

- executed in → Dieless cell 

- released by → Facility operator 

document 

### Part CAD model 

Source: CAD import, read only 

- STEP/IGES source file 

- Revision 

- Design authority 

- Tolerance callouts 

record 

### Formability analysis 

- Material verdict 

- Predicted thinning 

- Predicted springback 

- attached to → Part CAD model 

record 

### In-process metrology scan 

- Scan instrument id 

- Calibration state 

- Deviation map against CAD Conforming Out of tolerance 

- scored by → Cell model service 

record 

### Force trace 

- Arm 

- Stylus 

- Peak load 

- Signature residual 

record 

### Work order 

Source: The production systems, read only 

- Work order number 

- Aircraft 

- Due date 

- Priority 

record 

### Nonconformance 

- Disposition 

- Authorised person 

- Evidence pack 

- raised on → Formed structural part 

person 

### Facility operator 

- Training record 

- Task qualification 

- Shift 

system 

### Cell model service 

- Model version 

- Weights hash 

- Thresholds Released Shadow Superseded Rolled back §02 Reference design 

## An engine MRO shop floor 

Industrial AI Reference Architecture for an Engine MRO Shop Floor in the United States. 

15 objects · United States · DOI 10.5281/zenodo.24048571 Read the full design 

asset 

### Engine 

Source: Maintenance and engineering system 

- Serial number 

- Engine type 

- Customer 

- Workscope 

- Promised release date 

- Gate position Inducted Disassembled In repair In assembly In test Released 

- Customer → Customer 

- Workscope → Workscope 

- Gate position → Gate 

actor 

### Customer 

Source: Customer workscope and contract terms 

- Contract terms 

- Promised date 

- Notification preferences 

record 

### Workscope 

Source: Customer workscope and contract terms 

- Scope items 

- Approval status 

- Change history 

record 

### Gate 

Source: Maintenance and engineering system 

- Gate number 

- Planned date 

- Actual date 

- Engine → Engine 

asset 

### Module 

Source: Maintenance and engineering system 

- Module type 

- Parent engine 

- Disposition 

- Parent engine → Engine 

- Disposition → Disposition 

- Repair route → Repair order 

asset 

### Part 

Source: Parts tracking and inventory system 

- Serial number 

- Part number 

- Current location In stock In repair On order Installed 

- Module → Module 

event 

### Inspection finding 

Source: Inspection findings records 

- Finding description 

- Engine manual reference 

- Inspector 

- Engine manual → Engine 

record 

### Disposition 

Source: Inspection findings records 

- Disposition type 

- Approver 

- Basis 

record 

### Repair order 

Source: Vendor repair order system 

- Vendor 

- Part 

- Promised date Open In work Late Closed 

- Vendor → Vendor 

- Part → Part 

actor 

### Vendor 

Source: Vendor repair order system 

- Approved services 

- On-time record 

- Lead times 

record 

### Purchase order 

Source: Material purchasing system 

- Material 

- Quantity 

- Need date 

- Material → Material lot 

asset 

### Material lot 

Source: Parts tracking and inventory system 

- Lot number 

- Condition 

- Certification Quarantined 

record 

### Build slot 

Source: Maintenance and engineering system 

- Engine 

- Slot date 

- Stand 

- Engine → Engine 

event 

### Test 

Source: Test cell data 

- Engine 

- Test cell 

- Parameters 

- Engine → Engine 

- Test cell booking → Build slot 

record 

### Release 

Source: Maintenance and engineering system 

- Engine 

- Return to service date 

- Approving person 

- Engine → Engine §03 Reference design 

## Depot Operating Object Model 

Depot Operating Object Model: Ontologies for Unifying Factory Systems From Test Cell to Part Lot. 

14 objects · United States · DOI 10.5281/zenodo.23570177 Read the full design 

asset 

### Power Pack 

Source: The production control system 

- Power pack serial 

- Engine model 

- Transmission model 

- Vehicle series it returns to 

- Rebuild work order 

- Current shop Received Disassembled In rebuild Awaiting test On test Test failed, returned for rework Passed, released 

- tested on → Power Pack Test Cell 

- returns to → Vehicle Hull 

- records → Test Run 

asset 

### Vehicle Hull 

Source: The production control system 

- Hull serial 

- Vehicle series 

- Hull condition code 

asset 

### Machine Tool 

Source: The maintenance system 

- Machine ID 

- Shop 

- Controller type or analogue 

- instrumented by → Machine Sensor 

asset 

### Power Pack Test Cell 

Source: The test cell's own software 

- Test cell ID 

- Transducer set 

asset 

### Machine Sensor 

Source: The maintenance system 

- Machine ID 

- Gateway 

- Sample rate 

system 

### Edge Gateway 

Source: The on-site edge box 

- Gateway ID 

- Machine group 

- Buffered events 

- Clock offset 

- Last sync 

- carries → Machine Sensor 

record 

### Production Work Order 

Source: The production control system 

- Order number 

- Power pack 

- rebuilds → Power Pack 

- draws → Part Lot 

record 

### Maintenance Work Order 

Source: The maintenance system 

- Work order number 

- Machine Proposed Approved Scheduled In work Complete Declined 

- targets → Machine Tool 

record 

### Schedule Proposal 

Source: The production control system 

- Proposal ID 

- Horizon 

- Machine availability inputs Accepted Modified Declined 

- reorders → Production Work Order 

material 

### Part Lot 

Source: The inventory system 

- Lot number 

- Part number 

- Quantity drawn 

- issued to → Machine Tool 

event 

### Test Run 

Source: The test cell's own software 

- Run ID 

- Power pack serial 

- Scripted cycle profile 

- produces → Run Report 

document 

### Run Report 

Source: The test cell's own software 

- Run ID 

- Open format file reference 

- Parameter table Draft Signed 

- signed by → Operator Role 

actor 

### Operator Role 

Source: The on-site identity service (Keycloak) 

- Role code 

- Shift 

- Qualification 

- Sign-off authority 

measure 

### Condition Indicator 

Source: Computed in the model from the time series store 

- Machine ID 

- Signal (vibration velocity, spindle load) 

- Zone 

- trends against → Machine Tool §04 Systems of record 

## It reads the systems you already run. 

The ontology is a projection of your systems of record, never another copy. The records stay in those systems, under your control. These are the sources the designs above read from. CAD import, read only The production systems, read only Maintenance and engineering system Customer workscope and contract terms Parts tracking and inventory system Inspection findings records Vendor repair order system Material purchasing system Test cell data The production control system The maintenance system The test cell's own software The on-site edge box The inventory system The on-site identity service (Keycloak) Computed in the model from the time series store §05 Other industries 

## An ontology for every industry that runs America. Ontology for 

### Power and Utilities → Ontology for 

### Water → Ontology for 

### Ports and Logistics → Ontology for 

### Rail → Ontology for 

### Energy and Mining → Ontology for 

### Advanced Manufacturing → 

Start here 

## Build your aerospace and defense ontology in house. 

Your engineers build it. Your organization owns it. It runs on models you hold. Request a trial See Aineko work
