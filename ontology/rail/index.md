Canonical: https://americanstack.ai/ontology/rail/

Ontology for 

# Rail 

Cars, wheels and detectors read together, days before a stop alarm. Request a trial See Aineko work 

Built on open reference designs for American industry 

Do not start from an empty page. Start from a published reference design for your industry. 

Each design is written so that an American operator can take it in house, build the ontology with its own engineers and run it on open weight models of United States origin that it holds. 2 reference designs 28 objects modelled 26 typed links between them 9 sources of record read §01 Reference design 

## Consist Watch 

Consist Watch: Executing the Operator's Own Fault Logic Across a 225-Car Commuter Fleet. 

14 objects · United States · DOI 10.5281/zenodo.23365118 Read the full design 

asset 

### Commuter car 

- Car number in the RRD 

- Active cab (F Cab Active / R Cab Active) 

- GPS location from the car system router 

- Vehicle battery voltage (24 to 48 VDC nominal 37.5 V system) 

- In-service status in service removed from service in yard under prototype test 

- monitoring module → Onboard monitoring module 

- car system router → Car system router 

- digital input channel → Digital input channel 

- analog input channel → Analog input channel 

asset 

### Onboard monitoring module 

- Module serial number 

- Enclosure IP62 rating and 8x8x8 inch footprint 

- Firmware version 

- Last telemetry heartbeat 

- Spare or installed state reporting stale failed spare 

asset 

### Car system router 

- Cellular connection state 

- GPS fix quality 

- NAT and port-forwarding configuration 

- M12 X-code ethernet link to the module 

measure 

### Digital input channel 

- Voltage threshold (1 when 24 to 48 VDC, not below 24 VDC) 

- State 0/1 

- Owning car on off 

measure 

### Analog input channel 

- Conditioned value and unit 

- Conditioning performed onboard or externally 

event 

### Active fault 

- Activation time and clear time 

- Severity 

- Car and GPS location at activation active acknowledged cleared resolved 

- produced by → Analog input channel 

- on car → Commuter car 

- logged as → Fault history record 

- notifies through → Alert notification 

record 

### Fault history record 

- Logged fault with values 

- Time fault occurred and time fault cleared 

- Resettable counter value (DBOL, Failed Blower, No Power) 

- Car and subsystem 

record 

### Alert notification 

- Channel (email or text message) 

- Recipient group 

- Severity 

- Sent time and acknowledgement time sent delivered acknowledged escalated 

- sent to → Notification recipient group 

actor 

### Mechanical desk controller 

- Shift 

- Fleet view or single-vehicle view in use 

- User-specific configuration 

- responsible for → Active fault 

- works at → Control center mechanical desk 

person 

### Yard employee 

- Yard 

- Assigned smart device 

- Shift 

- works at → Yard office 

site 

### Control center mechanical desk 

- Fleet-wide active fault view 

- PF&I-style graphical screen 

- Historical data window 

site 

### Yard office 

- Trains in the yard 

- Pre-departure fault checks 

- Smart-device access 

record 

### Slippery rail hotspot 

- GPS location 

- Slip/slide counts from SS1-SS4 across all trains 

- Contributing cars and dates 

- Seasonal trend over 13 months 

- contributing cars → Commuter car 

actor 

### Notification recipient group 

- Severity levels routed 

- Member roles 

- Channels (email, text) §02 Reference design 

## Wayside Trend Watch 

Wayside Trend Watch: Days of Warning Before Any Stop Alarm. 

14 objects · United States · DOI 10.5281/zenodo.23556421 Read the full design 

asset 

### Freight Car 

Source: Railinc Umler registry and the railroad's CMMS master data 

- Reporting mark 

- Car number 

- Owner railroad 

- Home or foreign car 

- Car type 

- Capacity In service Bad ordered Set out Shopped Retired 

- rides on → Wheelset 

asset 

### Locomotive 

Source: The railroad's maintenance system (CMMS/EAM) locomotive master data 

- Road number 

- Model 

- Build year 

asset 

### Axle Bearing (Roller Bearing) 

Source: The railroad's maintenance system (CMMS/EAM) master data, keyed to the serialized component 

- Car or locomotive id 

- Axle position 

asset 

### Wheelset 

Source: The railroad's maintenance system (CMMS/EAM) master data, keyed to the serialized component 

- Car or locomotive id 

- Axle position 

- Wheel diameter 

- paired with → Axle Bearing (Roller Bearing) 

asset 

### Traction Motor 

Source: The railroad's maintenance system (CMMS/EAM) locomotive master data 

- Locomotive id 

- Truck position 

- Install date 

- mounted on → Locomotive 

asset 

### Wayside Detector 

Source: Wayside detector network 

- Subdivision 

- Milepost 

- Scan configuration 

- produced → Detector Reading 

asset 

### Track Segment 

Source: The railroad's track charts 

- Subdivision 

- Milepost range 

- Track class 

- carries → Track Geometry Exception 

- spaces → Detector Reading 

measure 

### Detector Reading 

Source: Wayside detector network 

- Detector 

- Train 

- Car id 

- Axle position 

- Timestamp 

- Ambient temperature 

- taken by → Train 

- measures → Axle Bearing (Roller Bearing) 

- measures → Wheelset 

record 

### Trend Flag 

- Flagged asset 

- Source readings 

- Slope 

- Projected threshold crossing 

- Warning interval against detector spacing 

- Disposition Open Confirmed Dismissed Work order raised 

- flags → Detector Reading 

record 

### Work Order 

Source: Railroad maintenance system (CMMS/EAM) 

- Work order number 

- Asset 

- Fault code 

- resolves → Trend Flag 

record 

### Track Geometry Exception 

Source: Contractor geometry reports, digitized into the pipeline 

- Segment 

- Parameter 

record 

### Rail Flaw Indication 

Source: Contractor rail flaw reports, digitized into the pipeline 

- Segment 

- Milepost 

- Defect type 

record 

### AAR Interchange Record 

Source: Railinc Umler and interchange services (read only) 

- Car 

- Owning railroad 

- files against → Freight Car 

event 

### Train 

Source: Wayside detector network 

- Symbol 

- Date 

- Consist 

- consist → Freight Car §03 Systems of record 

## It reads the systems you already run. 

The ontology is a projection of your systems of record, never another copy. The records stay in those systems, under your control. These are the sources the designs above read from. Railinc Umler registry and the railroad's CMMS master data The railroad's maintenance system (CMMS/EAM) locomotive master data The railroad's maintenance system (CMMS/EAM) master data, keyed to the serialized component Wayside detector network The railroad's track charts Railroad maintenance system (CMMS/EAM) Contractor geometry reports, digitized into the pipeline Contractor rail flaw reports, digitized into the pipeline Railinc Umler and interchange services (read only) §04 Other industries 

## An ontology for every industry that runs America. Ontology for 

### Power and Utilities → Ontology for 

### Water → Ontology for 

### Ports and Logistics → Ontology for 

### Aerospace and Defense → Ontology for 

### Energy and Mining → Ontology for 

### Advanced Manufacturing → 

Start here 

## Build your rail ontology in house. 

Your engineers build it. Your organization owns it. It runs on models you hold. Request a trial See Aineko work
