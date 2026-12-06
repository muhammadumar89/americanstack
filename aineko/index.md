Canonical: https://americanstack.ai/aineko/

Aineko · The coding agent 

# Describe your operation. Aineko builds the ontology. 

Aineko is our AI coding agent. It turns a plain description of how you work into a governed ontology and a working application. It works inside your perimeter, and your engineers own what it writes. Request a trial See Aineko work 

Meet Aineko 

## Describe your operation. Aineko builds the ontology. 

Aineko is the coding agent inside Hyper Ontology. Tell it how your business works and it writes the objects, the lifecycles and the working application, while your engineers review every step. Everything it writes belongs to you. Hyper Ontology · Mining Safety ✦ Aineko open weights · on premises 

Semantics Modelled Haul Truck, Shovel Loader, Fixed Camera and Maintenance Work Order, and linked each order to the equipment it affects. Meaning Recorded that your teams also say Repair Ticket and Service Order. Kinetics Wrote the lifecycle. Work can only start on an assigned order. Agents Opened the gateway, so other agents follow the same rule. Application Built the application from the ontology. Ready for your review. 

Ask anything or type @ to mention a tab or module Suggest the next module Analyse this app Explain this app 

Maintenance Work Order 

Also known as Repair Ticket Service Order · Domain: Operations and Maintenance workOrderNumber Single line label faultDescription Text orderStatus Choice governed priorityLevel Choice affectedHaulTruck Link → Haul Truck affectedShovelLoader Link → Shovel Loader faultyCamera Link → Fixed Camera 

Lifecycle of a Maintenance Work Order 

The server enforces every move. Nothing else is allowed. unassigned Assign assigned Start Work in_progress Complete completed in_progress Wait for Parts waiting_on_parts Start Work in_progress any open state Cancel cancelled 

Agents read the ontology before they act 

What exists · what it means · what may be called Call Start work on the work order Refused Cannot 'Start Work': orderStatus is 'unassigned', allowed from: assigned, waiting_on_parts Call Assign the work order Done unassigned → assigned Call Start work on the work order Done assigned → in_progress 

Ontology as Code 

Versioned, reviewed and run like everything else your engineers own src/
 models/ every object
 modules/ an API per object
 kinetics/ lifecycle rules
 validation/ every request
 mcp/ gateway for agents
 migrations/
 seeders/ // kinetics/maintenanceWorkOrder.ts if (order.orderStatus !== 'unassigned' ) {
 throw badRequest(
 `Cannot 'Assign': orderStatus is
 '${order.orderStatus}'`,
 'KINETICS_INVALID_TRANSITION');
}
return order.update(
 { orderStatus: 'assigned' }); 

Illustrative session · a mining safety ontology built on Hyper Ontology §01 Why it matters 

## Your engineers build it. The capacity stays in the country. 

A system built by outside hands leaves with them. Aineko works beside the operator's own engineers, who review every step. The skill to build and change the system stays inside the organization and inside the United States. §02 The factory 

## Build your ontology factory. 

Turn business intent and the systems you already run into validated production software. Agents plan, build and verify. Your team sets the goals and the policies. 

workOrderNumber orderStatus priorityLevel one shared model 

### Collections 

Every object, field and option of your business in one model, with types the whole company shares. 

Repair Ticket Service Order → Maintenance Work Order 

### Agent Semantics 

Plain language meaning and synonyms on every object, so an agent resolves a request and never guesses. 

unassigned assigned in_progress completed 

### Kinetics 

State machines with named transitions. The server refuses any move the lifecycle does not allow. 

Supervisor Maintainer Operator by area 

### Roles and Areas 

Who may see and do what, per object and per part of the business, enforced by the ontology itself. 

on record change on schedule on demand then act 

### Automation 

Workflows that react to events, run on a schedule and act on the ontology without leaving the studio. 

ERD 

### Living Diagram 

See every object and relation as a map. Trace any work order to the machines and people it touches. 

screens services documentation from the model 

### Application Builder 

Built into every ontology. Working applications follow the model, and change when the model changes. 

describe search invoke governed 

### Agent Gateway 

The door agents come through. It tells them what exists and holds them to the same rules as people. 

Start here 

## Bring one operation and one team. Ship your first ontology. 

Start with a guided trial on your own data, inside your own walls. Request a trial See Aineko work
