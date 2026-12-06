Canonical: https://americanstack.ai/ontology/ports-and-logistics/

Ontology for 

# Ports and Logistics 

Every berth, container, dock and shipment on one model, from the vessel call to the store. Request a trial See Aineko work 

Built on open reference designs for American industry 

Do not start from an empty page. Start from a published reference design for your industry. 

Each design is written so that an American operator can take it in house, build the ontology with its own engineers and run it on open weight models of United States origin that it holds. 5 reference designs 71 objects modelled 64 typed links between them 40 sources of record read §01 Reference design 

## Port Twin 

Port Twin: One Governed Digital Twin for Every Asset, Feed and Dollar. 

13 objects · United States · DOI 10.5281/zenodo.23126431 Read the full design 

asset 

### Berth 

Source: Port Community System 

- Berth ID 

- Alongside depth 

- Berth window 

- Occupancy state 

- Vessel draft limit Occupied Reserved Available 

- adjoins → Navigation channel 

- receives → Vessel movement record 

- belongs to → Parcel / facility 

asset 

### Navigation channel 

Source: GIS estate 

- Channel name 

- Design depth 

- Vertical datum 

- surveyed by → Bathymetric survey surface 

asset 

### Subsurface utility layer 

Source: GIS estate 

- Utility classification 

- Owner 

- Geometry 

- exposes → Utility gap record 

asset 

### Environmental sensor feed 

Source: Sensor telemetry 

- Parameter (air quality, water, noise) 

- Station 

- Cadence 

- monitors → Berth 

asset 

### Parcel / facility 

Source: GIS estate and the lease register 

- Parcel ID 

- Lease reference 

- Revenue line 

- hosts → Capital project 

- gates at → Truck movement record 

record 

### Bathymetric survey surface 

Source: Survey archive 

- Survey date 

- Vertical datum 

- Coverage 

record 

### Utility gap record 

Source: The twin's own records 

- Utility type 

- Location 

- Gap class (missing, incomplete, conflicting) Open Closed 

- → Berth 

record 

### Capital project 

Source: The finance backbone 

- Project name 

- Project ID 

- Division 

- → Berth 

record 

### Inspection record 

Source: The inspection system 

- Asset reference 

- Inspector 

- Date 

- references → Engineering document 

- → Berth 

event 

### Vessel movement record 

Source: AIS and the Port Community System 

- Vessel identifier 

- Position 

- Timestamp 

event 

### Truck movement record 

Source: Gate system 

- Appointment reference 

- Gate 

- Timestamp 

event 

### PCS message 

Source: Port Community System 

- Message type 

- Origin system 

- Update frequency 

- arrives via → Berth 

document 

### Engineering document 

Source: Document management system 

- Drawing number 

- Revision 

- Media type 

- Map features §02 Reference design 

## Terminal Pulse 

Terminal Pulse: Predicted Truck Turn Time and Live Yard Sight for a Container Terminal. 

12 objects · United States · DOI 10.5281/zenodo.23159331 Read the full design 

event 

### Vessel Call 

Source: Terminal operating system 

- Berth window 

- Discharge order 

- Crane split 

- ETA 

- Move count Planned Alongside Working Complete 

- discharges to → Container 

material 

### Container 

Source: Terminal operating system 

- ISO number 

- Size type 

- Weight 

- Hazard class 

- Seal state In yard In transit On vessel On rail Gate out 

- loads onto → Rail Cut 

site 

### Yard Block 

Source: Terminal operating system 

- Block id 

- Ground slots 

- Stack height 

- Assigned RTG 

- Housekeeping state Open Congested Closed 

- contains → Container 

- assigns → RTG 

asset 

### RTG 

Source: Crane management system (OEM) 

- Unit number 

- Cycle time 

- Fault codes 

- Fuel 

- Running hours Available Assigned Faulted Maintenance 

- lifts → Container 

asset 

### Ship to Shore Crane 

Source: Crane management system (OEM) 

- Crane number 

- Moves per hour 

- Cycle time 

- Fault codes Available Working Faulted Maintenance 

- works → Vessel Call 

event 

### Truck Visit 

Source: Gate operating system 

- Appointment 

- Gate in 

- Gate out 

- OCR reads 

- RFID tag 

- Turn time Appointment made Gate in In yard Gate out No show 

- carries → Container 

- enters through → Gate Lane 

asset 

### Gate Lane 

Source: Gate operating system 

- Lane id 

- OCR portal 

- Queue length 

- Exception type Open Exception hold Closed 

record 

### Rail Cut 

Source: Railroad switch lists 

- Cut id 

- Railroad 

- Cut off time 

- Car count 

- Ramp inventory Planned Loading Made Missed cut off 

asset 

### Reefer Plug 

Source: Reefer monitoring system 

- Plug id 

- Setpoint 

- Supply temp 

- Return temp 

- Power state In range Out of range trending Alarm 

- powers → Container 

person 

### Yard Person 

Source: Access control and TWIC readers 

- TWIC status 

- Zone authority 

- Employer 

- enters → Transfer Zone 

site 

### Transfer Zone 

Source: Terminal operating system 

- Zone geometry 

- Adjacent blocks 

- Pedestrian rule 

- Strobe location Clear Person present Conflict 

record 

### Safety Event 

Source: Incident document system 

- Event type 

- Camera evidence 

- Zone 

- Reported by 

- Disposition Detected Acknowledged Closed 

- occurs in → Transfer Zone §03 Reference design 

## Warehouse Twin Command 

Warehouse Twin Command: Live Slotting, Docks, Yards and Safety Vision for Warehousing and Intralogistics in the United States. 

14 objects · United States · DOI 10.5281/zenodo.23556416 Read the full design 

site 

### Distribution Center 

Source: The WMS site master 

- Square footage 

- Dock door count 

- Shift pattern 

- Camera count 

- WAN link 

- has → Dock Door 

- runs → Shift Lead 

- covers → Camera Zone 

asset 

### Dock Door 

Source: The yard management spreadsheet, until the dock and yard module becomes the yard system of record 

- Door number 

- Assigned trailer 

- Carrier appointment 

- assigned to → Shift Lead 

asset 

### Yard Trailer 

Source: The yard management spreadsheet, until the dock and yard module becomes the yard system of record 

- Trailer number 

- Carrier 

- Contents 

- staged at → Dock Door 

asset 

### Storage Slot 

Source: The warehouse management system 

- Aisle 

- Bay 

- Level 

- feeds → Pick Task 

material 

### SKU 

Source: The warehouse management system 

- Item number 

- Cube 

- Pick velocity 

- travels from → Dock Door 

- feeds → Pick Task 

record 

### Open Order 

Source: The warehouse management system 

- Order number 

- Customer 

- Line count 

record 

### Pick Task 

Source: The warehouse management system 

- Task id 

- Order 

- Slot 

- assigned to → Associate 

person 

### Associate 

Source: The labor management system 

- Employee id 

- Shift 

- Home zone 

record 

### Labor Shift 

Source: The labor management system 

- Date 

- Shift 

- Headcount by zone 

asset 

### Camera Zone 

Source: The video management system 

- Camera id 

- View 

- Zone type 

event 

### Safety Event 

- Event type 

- Zone 

- Camera Detected Under review Confirmed Coaching scheduled Closed Dismissed as false 

- detected by → Camera Zone 

- involves → Associate 

asset 

### Forklift 

- Truck id 

- Truck class 

- Current operator 

person 

### Shift Lead 

- Name 

- Shift 

- Zones owned 

- staffs → Labor Shift 

- owns the shift of → Associate 

record 

### Slotting Recommendation 

- Sku 

- From slot 

- To slot 

- Predicted walking saved 

- Move labor estimate Drafted Approved Executed Realized Expired 

- moves → SKU §04 Reference design 

## A cold chain from plant to store 

Industrial Data Ontology for a Cold Chain From Plant to Store in the United States. 

16 objects · United States · DOI 10.5281/zenodo.24048543 Read the full design 

material 

### Product 

Source: Plant manufacturing execution system 

- Product family 

- Listed food under the traceability rule 

- Temperature range 

- Shelf life 

material 

### Lot 

Source: Plant manufacturing execution system 

- Lot number 

- Production date 

- Transformation event 

asset 

### Pallet 

Source: Warehouse management system 

- License plate number 

- Dock time 

- Storage location In freezer On dock In transit Received 

- docks at → Dock 

- stored at → Location 

- held by → Custodian 

material 

### Case 

Source: Recall and complaint register 

- Case number 

- Complaint text 

- Retailer 

- raised by → Complaint 

- references → Lot 

event 

### Critical tracking event 

Source: Mixed: source system per event 

- Event type (shipping, receiving or transformation) 

- occurs at → Location 

actor 

### Custodian 

- Custodian name 

- Role (plant, cold store, carrier, retailer) 

site 

### Location 

Source: Warehouse management system 

- Site name 

- Custodian 

- Type (plant, cold store, distribution center, store) 

- run by → Custodian 

site 

### Dock 

Source: Warehouse management system 

- Dock door 

- Cold store 

- Dock schedule 

asset 

### Truck 

Source: Transportation management system 

- Carrier 

- Reefer unit 

- Telematics feed 

- reports → Reefer reading 

measure 

### Reefer reading 

Source: Carriers' reefer telematics 

- Temperature 

- Measurement point (ambient, return air, supply air or product simulating) 

event 

### Excursion 

Source: The warehouse dock log or the carriers' reefer telematics 

- Reading reference 

- Direction (warm or cold) 

- Duration 

- exposes → Lot 

record 

### Hold 

Source: Quality hold and release system 

- Hold reason 

- Exposed lots 

- Excursion reference 

- answers → Excursion 

record 

### Release 

Source: Quality hold and release system 

- Release basis 

- Evaluator 

- Date 

record 

### Complaint 

Source: Recall and complaint register 

- Complaint id 

- Case reference 

- Lot 

- references → Lot 

document 

### Receipt 

Source: Retailers' receiving notices 

- Receipt number 

- Retailer 

- Shipment line 

- reports → Case 

record 

### Traceability record 

Source: Produced by the object model itself 

- Lot 

- Full journey events 

- Production time (hours) 

- Requester 

- traces → Lot §05 Reference design 

## Carrier exception handling 

A Self-Improving AI System for Carrier Exception Handling in the United States. 

16 objects · United States · DOI 10.5281/zenodo.24048585 Read the full design 

actor 

### Shipper 

Source: Customer order feeds 

- Shipper account 

- Service agreement 

- Data terms 

- Notification preference 

- Required sign-off level 

record 

### Order 

Source: Customer order feeds 

- Order number 

- Shipper 

- Commodities 

- belongs to → Shipper 

record 

### Shipment 

Source: Transportation management system 

- Shipment ID 

- Load number 

- Mode (truckload or less than truckload) 

- moved by → Carrier 

record 

### Stop 

Source: Transportation management system 

- Sequence 

- Consignee 

- Appointment reference 

- carries → Appointment 

record 

### Appointment 

Source: Appointment scheduling tool 

- Appointment ID 

- Stop 

- Window 

- serves → Stop 

actor 

### Carrier 

Source: Transportation management system 

- MC / DOT number 

- Contract terms 

- Lanes served 

- rated by → Scorecard entry 

actor 

### Driver 

Source: Carrier tracking and visibility platform 

- Carrier 

- Hours of service status 

- Remaining drive time 

- drives for → Carrier 

event 

### Tracking event 

Source: Carrier tracking and visibility platform 

- Timestamp 

- Position 

- Heading and speed 

event 

### Exception 

Source: Email and chat threads 

- Exception type 

- Shipment 

- Raised at 

- Risk band 

- Cascade stops New Triaged Recovery drafted Approved Resolved Became claim 

- raised on → Shipment 

- classed as → Exception type 

- assigned to → Exception coordinator 

vocabulary 

### Exception type 

Source: The design's own governed vocabulary 

- Type code 

- Definition 

- Typical causes 

record 

### Action 

Source: Email and chat threads 

- Draft 

- Approver 

- Sent at Drafted Awaiting approval Approved Sent Acknowledged Declined 

- responds to → Exception 

record 

### Resolution 

Source: Email and chat threads 

- What was done 

- Time from exception Proposed Confirmed Promoted to standing fix 

- confirms → Exception 

record 

### Standing fix 

Source: The design's own governed vocabulary 

- Lane 

- Carrier 

- Consignee 

- binds → Carrier 

record 

### Claim 

Source: Claims system 

- Claim number 

- Shipment 

- Amount 

- settles against → Shipment 

record 

### Scorecard entry 

Source: Carrier scorecards and contracts 

- Carrier 

- Period 

- On time percentage 

actor 

### Exception coordinator 

Source: The design's own governed vocabulary 

- Shift 

- Approval authority §06 Systems of record 

## It reads the systems you already run. 

The ontology is a projection of your systems of record, never another copy. The records stay in those systems, under your control. These are the sources the designs above read from. Port Community System GIS estate Sensor telemetry GIS estate and the lease register Survey archive The twin's own records The finance backbone The inspection system AIS and the Port Community System Gate system Document management system Terminal operating system Crane management system (OEM) Gate operating system Railroad switch lists Reefer monitoring system Access control and TWIC readers Incident document system The WMS site master The yard management spreadsheet, until the dock and yard module becomes the yard system of record The warehouse management system The labor management system The video management system Plant manufacturing execution system Warehouse management system Recall and complaint register Mixed: source system per event Transportation management system Carriers' reefer telematics The warehouse dock log or the carriers' reefer telematics Quality hold and release system Retailers' receiving notices Produced by the object model itself Customer order feeds Appointment scheduling tool Carrier tracking and visibility platform Email and chat threads The design's own governed vocabulary Claims system Carrier scorecards and contracts §07 Other industries 

## An ontology for every industry that runs America. Ontology for 

### Power and Utilities → Ontology for 

### Water → Ontology for 

### Rail → Ontology for 

### Aerospace and Defense → Ontology for 

### Energy and Mining → Ontology for 

### Advanced Manufacturing → 

Start here 

## Build your ports and logistics ontology in house. 

Your engineers build it. Your organization owns it. It runs on models you hold. Request a trial See Aineko work
