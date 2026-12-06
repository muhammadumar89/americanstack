Canonical: https://americanstack.ai/ontology/water/

Ontology for 

# Water 

Plants, pumps and pipes in one picture, from the well to the permit limit. Request a trial See Aineko work 

Built on open reference designs for American industry 

Do not start from an empty page. Start from a published reference design for your industry. 

Each design is written so that an American operator can take it in house, build the ontology with its own engineers and run it on open weight models of United States origin that it holds. 1 reference designs 16 objects modelled 14 typed links between them 5 sources of record read §01 Reference design 

## A water utility ontology 

Industrial Data Ontology for a Water Utility in the United States. 

16 objects · United States · DOI 10.5281/zenodo.23889772 Read the full design 

site 

### Treatment plant 

Source: GIS 

- Plant ID 

- Permit number 

- Service population 

- Process units 

- Distribution zone served 

- held to → Permit limit 

site 

### Well 

Source: GIS 

- Well ID 

- Aquifer 

- Pumping capacity 

site 

### Distribution reservoir 

Source: GIS 

- Reservoir ID 

- Capacity 

- stores for → Pressure zone 

site 

### Pump station 

Source: GIS 

- Station ID 

- Zone served 

- Telemetry path (radio or leased line) 

- feeds → Pressure zone 

- reports through → RTU 

site 

### Lift station 

Source: GIS 

- Station ID 

- Wet well size 

- Force main 

site 

### Pressure zone 

Source: GIS 

- Zone ID 

- Service connections 

- Hydraulic grade 

- served by → Treatment plant 

asset 

### Pump 

Source: CMMS 

- Asset number 

- Tag 

- Duty or standby 

- runs at → Pump station 

- maps to → Tag 

asset 

### Pipe segment 

Source: GIS 

- GIS feature ID 

- Material 

- Diameter 

- carries for → Pressure zone 

asset 

### PLC 

Source: Historian 

- Controller model 

- Original integrator 

- Firmware revision 

asset 

### RTU 

Source: Historian 

- RTU ID 

- Radio channel or leased line 

- Scan rate 

measure 

### Tag 

Source: Historian 

- Tag name 

- Namespace (legacy or new) Unmapped Proposed Confirmed 

- sourced from → RTU 

event 

### Alarm 

Source: Historian 

- Alarm tag 

- Priority 

- Timestamp Active Acknowledged Resolved 

- raised on → Tag 

- attaches to → Pump 

record 

### Work order 

Source: CMMS 

- Work order number 

- Asset number 

- Type 

- opened on → Pump 

record 

### Sampling point 

Source: LIMS 

- Sample point ID 

- Permit 

- Location 

record 

### Lab result 

Source: LIMS 

- Sample ID 

- Parameter 

- Result value 

- compared to → Permit limit 

- linked to → Sampling point 

record 

### Permit limit 

Source: Permit records 

- Permit ID 

- Parameter 

- Limit value §02 Systems of record 

## It reads the systems you already run. 

The ontology is a projection of your systems of record, never another copy. The records stay in those systems, under your control. These are the sources the designs above read from. GIS CMMS Historian LIMS Permit records §03 Other industries 

## An ontology for every industry that runs America. Ontology for 

### Power and Utilities → Ontology for 

### Ports and Logistics → Ontology for 

### Rail → Ontology for 

### Aerospace and Defense → Ontology for 

### Energy and Mining → Ontology for 

### Advanced Manufacturing → 

Start here 

## Build your water ontology in house. 

Your engineers build it. Your organization owns it. It runs on models you hold. Request a trial See Aineko work
