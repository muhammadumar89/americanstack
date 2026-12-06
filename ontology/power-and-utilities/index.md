Canonical: https://americanstack.ai/ontology/power-and-utilities/

Ontology for 

# Power and Utilities 

The grid as one model, from the substation and the feeder to the evidence an auditor asks for. Request a trial See Aineko work 

Built on open reference designs for American industry 

Do not start from an empty page. Start from a published reference design for your industry. 

Each design is written so that an American operator can take it in house, build the ontology with its own engineers and run it on open weight models of United States origin that it holds. 4 reference designs 60 objects modelled 53 typed links between them 35 sources of record read §01 Reference design 

## Feeder Firewatch 

Feeder Firewatch: Live Ignition and Outage Risk for Every Distribution Feeder. 

14 objects · United States · DOI 10.5281/zenodo.23159328 Read the full design 

site 

### Substation 

Source: SCADA 

- Substation ID 

- Feeder count 

- PTZ camera 

- Cellular coverage state 

- supplies → Feeder 

asset 

### Feeder 

Source: GIS 

- Feeder ID 

- Substation 

- Length 

- Wind exposure 

- divides into → Feeder segment 

asset 

### Feeder segment 

Source: GIS 

- Segment ID 

- Feeder ID 

- Conductor span 

- Last inspection date 

- carries → Pole 

asset 

### Pole 

Source: GIS 

- Pole number 

- Pole class 

- Installation year 

- Crossarm condition 

- Inspection photo link Inspected Pending inspection Defect found Replacement scheduled 

- documented by → Pole inspection record 

asset 

### Recloser 

Source: SCADA 

- Recloser ID 

- Feeder segment 

- Fast trip profile state 

- Fault counter Closed Open Locked out Fast trip enabled Fast trip disabled 

- protects → Feeder segment 

asset 

### Meter 

Source: AMI head end 

- Meter number 

- Feeder segment 

- Last 15-minute read 

- Last gasp timestamp Reporting Last gasp Dead Restored 

- monitors → Feeder segment 

record 

### Pole inspection record 

Source: Pole inspection spreadsheet 

- Pole number 

- Inspection date 

- Inspector 

- Defects found 

- Photo reference 

event 

### Outage event 

Source: Outage management system 

- Event ID 

- Affected meters 

- Start time 

- Cause code 

- Restoration time Reported Confirmed Crew assigned Restored 

- → Meter 

measure 

### Feeder segment ignition risk score 

Source: Risk model store 

- Segment ID 

- Score 

- Forecast horizon 

- Contributing signals 

- Model version 

- scores → Feeder segment 

event 

### Red flag warning 

Source: Weather and mesonet subscription 

- Warning ID 

- Counties 

- Wind gust 

- Relative humidity 

- Issue time Issued Expired 

- drives → Feeder segment ignition risk score 

asset 

### Wildfire camera station 

Source: Wildfire camera vendor portal 

- Station ID 

- Structure 

- Bearing coverage 

- Detection events Online Offline Buffering 

- watches → Substation 

actor 

### Field crew 

Source: Work management system 

- Crew ID 

- District 

- AVL position 

- Assigned work orders Available Dispatched On site Cleared 

- works → Work order 

record 

### Work order 

Source: Work management system 

- Order number 

- Asset 

- Priority 

- Crew 

- Approval trail Draft Pending approval Approved Assigned Work done Closed 

record 

### PSPS decision record 

Source: Originates in this design (no upstream system) 

- Feeder segments 

- Recommendation 

- Approving operator 

- Rationale 

- PUCT notification reference Recommended Approved Declined De-energised Re-energised 

- de-energises → Feeder segment §02 Reference design 

## Grid Context Watch 

Grid Context Watch: One system of context for OT Security and NERC CIP Evidence. 

14 objects · United States · DOI 10.5281/zenodo.23157957 Read the full design 

site 

### Substation 

Source: OT monitoring platform inventory (to be created) 

- Substation ID 

- CIP impact rating 

- Electronic security perimeter boundary 

- Sensor count 

- Criticality Not instrumented Sensor commissioned Baseline learning Monitoring 

- holds → OT Asset 

- hosts → Network Sensor 

- owes → CIP Evidence Artefact 

asset 

### OT Asset 

Source: OT monitoring platform inventory 

- IP/MAC address 

- Protocol (DNP3, TASE.2) 

- Vendor model 

- Firmware version 

- Last seen 

- CIP categorization Passively discovered Categorized Unidentified Retired 

- categorizes → CIP Evidence Artefact 

asset 

### Network Sensor 

Source: The procured OT monitoring sensors 

- SPAN/TAP source 

- Capture rate 

- Firmware version 

- Health status Commissioned Learning Monitoring Faulted 

- → OT Asset 

event 

### Anomaly Alert 

Source: OT monitoring platform detection store 

- Detection rule 

- MITRE ATT&CK for ICS technique 

- Associated activity group 

- Affected asset 

- Severity New Triaged Escalated Closed false positive 

- implicates → OT Asset 

- grouped into → Investigation Case 

- raised by → Detection Rule 

record 

### Investigation Case 

Source: The system of context 

- Linked alerts 

- Attached pcap evidence 

- Assigned analyst 

- Playbook applied Open In progress Pending vendor IR Closed 

- locks → Pcap Evidence Record 

record 

### Vulnerability Finding 

Source: OT monitoring platform 

- CVE 

- OT-corrected CVSS score 

- Risk level 

- Affected assets 

- Compensating controls guidance New Open Risk accepted Mitigated Closed Reopened 

- scores → OT Asset 

- assigned to → OT Security Analyst 

record 

### Detection Rule 

Source: OT monitoring platform 

- Signature or heuristic class 

- Protocol scope 

- Threshold 

- Tuning history Draft Tuned Disabled 

- seeded by → Threat Intelligence Item 

document 

### Threat Intelligence Item 

Source: Collective and sector intelligence feeds 

- IOC set 

- TTP mapping 

- Source (vendor, E-ISAC, DOE, INL) 

- Received date Received Evaluated Deployed to platform 

record 

### Pcap Evidence Record 

Source: Sensor capture store 

- Capture file (pcap/pcapng) 

- Sensor of origin 

- Linked case 

- Retention clock Captured Locked to case Retention expired 

document 

### CIP Evidence Artefact 

Source: The system of context 

- Log category 

- CIP standard reference (CIP-007, CIP-008) 

- Retention period 

- Audit reviewer Collected Reviewed Produced to auditor 

person 

### OT Security Analyst 

Source: The operator's directory 

- Role 

- RBAC entitlements 

- Training record 

system 

### SIEM 

Source: SIEM 

- Index set 

- Forwarder health 

- Data volumes 

system 

### Energy management system 

Source: Energy management system 

- Front-end RTU links 

- DNP3 point list 

- Scan settings 

- reports to → OT Asset 

system 

### Substation data platform 

Source: Substation data platform export 

- CSV header export schema 

- Export schedule 

- enriches → OT Asset §03 Reference design 

## OT vulnerability management at a utility 

A Self-Improving AI System for OT Vulnerability Management at a Utility in the United States. 

16 objects · United States · DOI 10.5281/zenodo.24048567 Read the full design 

site 

### Substation 

Source: Asset inventory and configuration baseline system 

- Substation ID 

- Region 

- Asset classes in scope 

- Protective relay count 

- Engineering workstation count 

- houses → Protective relay 

- hosts → Engineering workstation 

asset 

### Protective relay 

Source: Asset inventory and configuration baseline system 

- Asset ID 

- Vendor 

- Model 

- Firmware version 

- Serial number 

- Substation In service Out of service 

- made by → Vendor 

- runs → Firmware and software version 

- waits on → Outage window 

asset 

### Engineering workstation 

Source: Asset inventory and configuration baseline system 

- Asset ID 

- Operating system 

record 

### Firmware and software version 

Source: Asset inventory and configuration baseline system 

- Version string 

- Vendor 

- affected by → Advisory 

record 

### Configuration baseline 

Source: Asset inventory and configuration baseline system 

- Baseline ID 

- Asset or group 

actor 

### Vendor 

Source: Vendors' patch and advisory feeds 

- Vendor name 

- Advisory feed format 

- Notification lead time 

- publishes → Advisory 

document 

### Advisory 

Source: Vendors' patch and advisory feeds 

- Advisory ID 

- Publish date 

- Affected products 

- wakes → Cycle agent 

record 

### Vulnerability 

Source: National vulnerability advisories 

- CVE identifier 

- Severity score 

- Exploit status 

- scores → Advisory 

record 

### Applicability decision 

Source: The design's own record 

- Advisory 

- Affected devices Drafted Confirmed Rejected 

- answers → Advisory 

record 

### Disposition 

Source: The design's own record 

- Apply or mitigate 

- Outage window 

- Mitigation plan Drafted Approved Scheduled Closed 

- books → Outage window 

- raises → Change request 

- evidenced by → Evidence item 

record 

### Change request 

Source: Change management system 

- Change ID 

- Requested by 

- Affected assets 

event 

### Outage window 

Source: Change management system 

- Window start 

- Window end 

- Substation 

record 

### Work order 

Source: Work order system 

- Work order ID 

- Task 

- Asset 

document 

### Evidence item 

Source: Evidence repository for audits 

- Evidence ID 

- Change ID 

- Content hash 

record 

### Auditor question 

Source: Evidence repository for audits 

- Question 

- Asked at 

- Answer 

actor 

### Cycle agent 

Source: The design's own record 

- Agent name (applicability, disposition, evidence) Awaiting confirmation §04 Reference design 

## Baseline vegetation mapping 

Baseline: One Flight of 4 Band Orthoimagery and LiDAR for Vegetation Mapping. 

16 objects · United States · DOI 10.5281/zenodo.23186673 Read the full design 

site 

### Mapping Site 

Source: The operator's ArcGIS Enterprise 

- Mapping boundary geometry 

- 50-meter buffer 

- Area in acres 

- Purpose Acquisition pending Flown Processed Delivered Accepted 

- contains → Land Unit 

- contains → Dam 

site 

### Land Unit 

Source: The operator's ArcGIS Enterprise 

- Unit boundary geometry 

- Class 

- Area 

- Stewardship owner 

- contains → Watercourse 

asset 

### Watercourse 

Source: The operator's ArcGIS Enterprise 

- Alignment 

- Bank vegetation class 

- Identifier 

asset 

### Dam 

Source: The operator's ArcGIS Enterprise 

- Dam structure footprint 

- Operating agency 

- Reservoir pool extent 

- impounds → Watercourse 

event 

### Flight Mission 

Source: The survey firm's flight log 

- Acquisition date 

- Flight window compliance 

- Sun angle 

- Weather conditions 

- Flight lines flown Planned Flown Reflown Aborted 

- flew → 4-Band Aerial Camera System 

- flew → QL1 LiDAR Sensor System 

- positioned → GNSS/IMU Georeferencing Chain 

- acquired → Classified LAS Point Cloud 

- captured → Multispectral Orthoimagery Product 

asset 

### 4-Band Aerial Camera System 

Source: The survey firm 

- Bands R,G,B,NIR 

- Ground sample distance 

- Calibration date 

asset 

### QL1 LiDAR Sensor System 

Source: The survey firm 

- Pulse density setting 

- Scan angle 

- Calibration date 

system 

### GNSS/IMU Georeferencing Chain 

Source: The survey firm 

- Base station placement 

- Correction source 

- Test evidence 

record 

### Multispectral Orthoimagery Product 

Source: The operator's ArcGIS Enterprise 

- Tile scheme 

- Ground sample distance (3-inch) 

- Bands 

- Projection 

record 

### Classified LAS Point Cloud 

Source: The operator's ArcGIS Enterprise 

- LAS 1.4 version 

- Achieved pulse density 

- Classification schema 

- Vertical accuracy 

- produced → Bare-Earth and Highest-Hit DEMs 

record 

### Bare-Earth and Highest-Hit DEMs 

Source: The operator's ArcGIS Enterprise 

- Raster type 

- Cell size 

- Projection 

document 

### QA/QC Accuracy Report 

Source: The survey firm's QA 

- Checkpoints used 

- RMSE by axis 

- Error matrix 

- attests → Multispectral Orthoimagery Product 

- → Classified LAS Point Cloud 

document 

### Professional Services Agreement 

Source: The operator's contract records 

- Term (one year) 

- Task fee table 

- governs → Monthly Itemized Invoice 

document 

### Monthly Itemized Invoice 

Source: The operator's accounts 

- PO number 

- Agreement number 

- Hours by person and rate 

person 

### Contractor Project Manager 

Source: The survey firm 

- Contact information 

- Reporting cadence 

- reports to → Operator Project Manager 

person 

### Operator Project Manager 

Source: The operator's directory 

- Direct reporting line 

- Approval authority §05 Systems of record 

## It reads the systems you already run. 

The ontology is a projection of your systems of record, never another copy. The records stay in those systems, under your control. These are the sources the designs above read from. SCADA GIS AMI head end Pole inspection spreadsheet Outage management system Risk model store Weather and mesonet subscription Wildfire camera vendor portal Work management system Originates in this design (no upstream system) OT monitoring platform inventory (to be created) OT monitoring platform inventory The procured OT monitoring sensors OT monitoring platform detection store The system of context OT monitoring platform Collective and sector intelligence feeds Sensor capture store The operator's directory SIEM Energy management system Substation data platform export Asset inventory and configuration baseline system Vendors' patch and advisory feeds National vulnerability advisories The design's own record Change management system Work order system Evidence repository for audits The operator's ArcGIS Enterprise The survey firm's flight log The survey firm The survey firm's QA The operator's contract records The operator's accounts §06 Other industries 

## An ontology for every industry that runs America. Ontology for 

### Water → Ontology for 

### Ports and Logistics → Ontology for 

### Rail → Ontology for 

### Aerospace and Defense → Ontology for 

### Energy and Mining → Ontology for 

### Advanced Manufacturing → 

Start here 

## Build your power and utilities ontology in house. 

Your engineers build it. Your organization owns it. It runs on models you hold. Request a trial See Aineko work
