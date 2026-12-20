# Statement of Work

**SAR Systems Integration Practicum**
**Sensor Infrastructure, OSC Protocols, and Responsive Media Control**

- Intern: Gabriel Aguilar
- Faculty Supervisor: Dr. David B. Smith
- Department: Entertainment Technology
- Sponsoring Organization: Center for Holistic Integration (CHI)
- Project: Self-Aware Room (SAR)
- Term: Fall 2026
- Required Internship Commitment: 120 hours
- Completion: Upon completion of the required hours and agreed final deliverables
- Status: Final Draft for Review

## 1. Internship Overview

This internship provides a supervised practicum in the systems integration of physical sensing, network communication, realtime media control, and theatrical show-control technologies within the Center for Holistic Integration's Self-Aware Room (SAR) research environment.

Gabriel Aguilar will contribute directly to the development, integration, testing, standardization, and documentation of working SAR infrastructure. The work will focus particularly on pathways connecting physical sensors and acquisition systems to TouchDesigner; communication among TouchDesigner, the SAR Semantic Engine, and related computational services; and the exchange of control information between TouchDesigner and QLab.

A second major emphasis is standardization. Multiple Computer Engineering Technology (CET) students and other collaborators may develop individual sensing modules using different sensors, microcontrollers, acquisition methods, and communication technologies. The internship will help establish common physical, electrical, communications, software, and documentation interfaces so that independently developed devices can participate in SAR as modular components rather than as isolated prototypes.

## 2. Relationship to Concurrent Academic Work

Gabriel is concurrently engaged in an Independent Study and a Culmination Project. These activities may inform one another, but they serve distinct academic and professional purposes and should maintain identifiable bodies of work.

| Activity | Primary Purpose | Nature of Work | Principal Outcome |
| --- | --- | --- | --- |
| Independent Study | Develop spatial-design competency | Learning, experimentation, scenic/virtual design, fabrication translation | Spatial-design studies and evidence of an evolving design methodology |
| Internship | Contribute to functioning SAR infrastructure | Practicum, implementation, integration, testing, standardization, documentation | Reusable SAR systems, protocols, interfaces, tools, and technical documentation |
| Culmination Project | Synthesize Gabriel's competencies into an authored final work | Creative and technical authorship, production, presentation | Finished culmination work and its project-specific supporting documentation |

The three activities may share knowledge and infrastructure without duplicating assessment. Techniques learned in the Independent Study may be applied during the Internship or Culmination. Infrastructure developed during the Internship may be used by the Culmination. The Culmination may expose new technical requirements that become relevant to SAR development.

However, internship work must remain independently valuable to SAR. The internship should not consist solely of building Gabriel's individual Culmination system, and project-specific creative or production decisions for the Culmination should not automatically be counted as internship deliverables. The intended relationship is: learn through the Independent Study, contribute through the Internship, and synthesize through the Culmination.

## 3. Primary Internship Objective

The primary objective is to establish reusable and documented systems-integration pathways through which physical sensing devices, realtime media systems, semantic computation, and theatrical control systems can communicate reliably within SAR.

**Physical Sensor -> Local Acquisition -> Standardized SAR Node -> Network / Message Layer -> TouchDesigner -> Semantic Engine -> TouchDesigner / Media Logic -> QLab / Output Systems**

Not every device or workflow must use every stage. One purpose of the practicum is to determine where standardization provides value and where the architecture should remain flexible.

## 4. Workstream A: Physical Sensor Integration

Gabriel will assist in establishing pathways through which physical sensing devices enter the SAR environment. Individual sensor modules may be designed and fabricated by CET students or other collaborators. Gabriel's systems-integration role is to help establish, test, and document the interfaces through which those modules become interoperable parts of SAR.

- Integrate selected sensors with Arduino, ESP32, USB, networked, or other appropriate acquisition systems.
- Test analog, digital, serial, USB, Wi-Fi, Bluetooth, OSC, or other relevant communication pathways.
- Develop conventions for device identity, addressing, registration, and configuration.
- Test update rates, data integrity, latency, reconnection, and reliability.
- Normalize, calibrate, and document incoming sensor values and units.
- Develop logging, diagnostic, heartbeat, health, timeout, and fault-reporting practices.
- Develop simulated sensor inputs where useful so downstream systems can be tested without physical hardware.
- Produce documentation that allows future students to integrate additional devices.

## 5. Workstream B: SAR Sensor Integration Standard

Gabriel will contribute to a common SAR Sensor Integration Standard so that independently developed devices can be installed, powered, connected, identified, tested, serviced, and replaced predictably.

### 5.1 Physical and Mounting Standards

- Preferred enclosure approaches and service access.
- Standard attachment points and orientation requirements.
- Compatibility with the room's modular mounting infrastructure, including 80/20 systems where appropriate.
- Wall, ceiling, tripod/threaded, clamp, magnetic, or other approved mounting approaches.
- Visibility of status indicators and access to connectors or controls.
- Device labeling, cable identification, strain relief, and cable-management practices.
- Replaceability, maintenance, calibration access, and physical protection.

### 5.2 Power Standards

- Approved supply voltages and power-source conventions.
- Documentation of voltage, current, regulation, grounding, and polarity requirements.
- Connector and labeling conventions.
- Protection practices appropriate to the device.
- Cable routing, strain relief, and serviceability.

### 5.3 Communications Standards

- Approved physical and network interfaces.
- Network configuration and addressing conventions.
- Device discovery or registration where appropriate.
- Expected update rates and data formats.
- Heartbeat, availability, timeout, and reconnection behavior.
- Fault and degraded-operation reporting.

The goal is not necessarily one hardware solution for every sensor. The standard should define a limited set of predictable interfaces through which heterogeneous devices can participate in a common SAR ecosystem.

## 6. Workstream C: TouchDesigner Integration Layer

Gabriel will contribute to reusable TouchDesigner components and conventions that ingest, identify, normalize, monitor, visualize, and expose SAR sensor information without requiring a new ad hoc network for every device.

- Reusable sensor-ingestion components.
- Standard channel and parameter naming.
- Device identification and metadata handling.
- Normalization, scaling, filtering, and calibration parameters.
- Timestamp, heartbeat, availability, error, and fault indicators.
- Diagnostic visualization and logging.
- Simulation inputs and test modes.
- Mappings between sensor information and downstream SAR services.

The integration layer should preserve distinctions among raw observations, derived information, semantic interpretations, and media/control actions. A sensor reports observations; higher-level meaning should be generated at an appropriate later stage of the computational pipeline.

## 7. Workstream D: SAR OSC Communication Library

Gabriel will participate in developing a standardized OSC vocabulary and interface specification for communication among SAR subsystems. The objective is to replace collections of one-off OSC addresses with a coherent, documented message architecture.

- **/sar/device/...** Device identity, heartbeat, availability, configuration, and faults.
- **/sar/sensor/...** Direct sensor observations.
- **/sar/derived/...** Calculated, filtered, aggregated, or fused information.
- **/sar/semantic/...** Higher-level states, interpretations, or recommendations produced by the Semantic Engine.
- **/sar/media/...** Responsive-media parameters and requested media states.
- **/sar/qlab/...** QLab cue, state, acknowledgment, and control communication.
- **/sar/system/...** Global modes, overrides, diagnostics, faults, and system-level state.

For significant OSC messages, the library should document, where applicable: address and message purpose; source and destination; argument type and units; expected range or enumerated values; update behavior and timing expectations; timestamp and freshness requirements; acknowledgment behavior; authority to generate, approve, override, or respond to the message; expected behavior when data are missing, stale, malformed, or unavailable.

## 8. Workstream E: TouchDesigner-QLab Signal Flow

Gabriel will implement, test, and document communication between TouchDesigner and QLab. The objective is not simply to demonstrate OSC connectivity but to establish reliable theatrical workflows suitable for realtime operation.

- QLab triggering or informing TouchDesigner behavior.
- TouchDesigner triggering or requesting QLab cues.
- QLab reporting current cue or show state where useful.
- Synchronization and acknowledgment of media states.
- Manual versus automated control and operator override.
- Fallback and fault behavior.
- Prevention of unintended recursive control or feedback.
- Appropriate division of authority between TouchDesigner and conventional show control.

## 9. Workstream F: Semantic Engine Communication

Gabriel will assist in implementing and testing communication between TouchDesigner and the SAR Semantic Engine, including the transport of normalized observations or derived information to the Semantic Engine and the receipt of semantic states, classifications, confidence information, or recommendations.

- Define and test Semantic Engine input and output messages.
- Translate semantic outputs into TouchDesigner-readable states.
- Route appropriate states toward QLab or other media systems.
- Preserve distinctions between direct observation and inference.
- Represent uncertainty or confidence where the Semantic Engine provides it.
- Test delayed, missing, stale, or unavailable semantic information.
- Log semantic exchanges for debugging and evaluation.
- Develop test messages or simulators so integration can proceed without the complete Semantic Engine online.

## 10. Integration and Test Harness

Where feasible, Gabriel will develop or contribute to an SAR integration/test environment that allows independently developed devices and software modules to be validated without requiring the complete Self-Aware Room to be operational.

- Simulated sensor messages and controllable test values.
- Incoming OSC monitoring and message inspection.
- Device discovery or registration tests.
- Heartbeat and availability monitoring.
- Visualization of sensor values, units, ranges, and update rates.
- Detection of malformed, missing, or stale messages.
- Fault and disconnect simulation.
- Semantic Engine test messages.
- TouchDesigner output verification.
- QLab communication tests.

The test harness should reduce integration bottlenecks by allowing CET and other teams to determine whether their devices conform to SAR expectations before full-room integration.

## 11. Collaboration and Division of Responsibilities

The internship operates within a collaborative development environment. Responsibilities may overlap as needed, but the following division provides a working organizational model.

| Team / Role | Primary Responsibility |
| --- | --- |
| CET / Sensor Teams | Design, construct, program, and validate specific sensing modules and acquisition hardware. |
| Gabriel / Systems Integration Internship | Develop and maintain common integration pathways, standards, TouchDesigner interfaces, OSC communication, testing, and documentation. |
| Semantic Engine Team | Develop computational interpretation and higher-level semantic processing. |
| Media / SAR Production Teams | Use observations and semantic states to produce responsive audio, visual, spatial, theatrical, or other output behavior. |

## 12. Documentation and Repository Expectations

Documentation is an essential internship responsibility. Gabriel should maintain a continuing technical record sufficient for another student or researcher to understand, reproduce, troubleshoot, and extend the work.

- System architecture and signal-flow diagrams.
- Wiring, connector, mounting, and power documentation.
- Device specifications and integration requirements.
- OSC namespace and interface documentation.
- TouchDesigner network/component descriptions.
- QLab workspace or communication examples where appropriate.
- Firmware, code, configuration, and dependency information.
- Setup, calibration, test, and troubleshooting procedures.
- Known issues, limitations, and unresolved questions.
- Photographs, screenshots, and test evidence.
- Version history and development log.

Where appropriate, materials should be maintained within GitHub or other CHI-approved repositories using clear naming, version-control, and documentation practices.

## 13. Internship Hours and Completion

The internship requires a total of 120 documented hours. It begins during the Fall 2026 semester and concludes upon completion of the required hours and the final deliverables agreed upon during the internship, subject to applicable College and program requirements.

Approved internship activities may include: hardware integration, assembly, and testing; software, firmware, TouchDesigner, or OSC development; system integration and troubleshooting; technical meetings and coordination with project teams; research necessary to complete assigned technical work; fabrication or mounting-system development; test-harness and validation work; documentation, diagrams, specifications, and repository maintenance; preparation and packaging of final internship deliverables.

Hours should be logged contemporaneously with a concise description of the work performed. The internship is not defined solely by a semester endpoint; completion is based on fulfillment of the 120-hour requirement and agreed final deliverables.

## 14. Final Deliverables

SAR is an active research-and-development environment. The precise final deliverable set will therefore be determined and refined during the internship in consultation with the faculty supervisor. Deliverables should respond to actual project needs rather than being artificially fixed before the most consequential integration problems are known.

Potential deliverable categories include:

- SAR Sensor Integration Standard covering mounting, enclosure, power, communications, identity, status, and documentation.
- One or more reference sensor-node implementations demonstrating the standard end to end.
- Reusable TouchDesigner sensor-integration components.
- SAR OSC Library and interface specification.
- Semantic Engine-TouchDesigner communication implementation and documentation.
- TouchDesigner-QLab communication implementation and documentation.
- System architecture and signal-flow diagrams.
- Integration/test harness and validation procedures.
- Hardware, mounting, enclosure, or interface prototypes.
- Test results, troubleshooting guidance, and known-issues documentation.
- GitHub repositories and reusable technical documentation.

Not every category is required. At the conclusion of the internship, Gabriel will submit a coherent final package documenting the work completed, its current operational status, known limitations, remaining issues, and recommended next steps. Final deliverables will be identified within the internship as project priorities become clear.

## 15. Relationship to the Culmination Project

Gabriel's concurrent Culmination Project may use systems, protocols, components, or infrastructure developed through this internship. Such reuse is encouraged when it demonstrates that SAR infrastructure can support an authentic production context.

The internship, however, must leave behind reusable value for SAR independent of Gabriel's individual Culmination. If a TouchDesigner component, OSC protocol, sensor interface, QLab pathway, or other system is developed initially because the Culmination needs it, internship work should generalize and document that component sufficiently for future SAR users where doing so falls within the internship scope.

Conversely, creative authorship, scenic choices, content creation, dramaturgical decisions, and production work specific to the Culmination remain part of the Culmination Project unless separately identified as legitimate SAR infrastructure work.

## 16. Assessment Criteria

- **Completion of Hours:** Completion and documentation of the required 120 internship hours.
- **Technical Contribution:** Meaningful contribution to functioning SAR infrastructure.
- **Systems Thinking:** Ability to understand individual devices and software modules within the larger sensing-computation-media architecture.
- **Standardization and Reuse:** Contribution to reusable interfaces, conventions, and components rather than exclusively one-off solutions.
- **Reliability and Testing:** Evidence of incremental testing, validation, fault identification, and troubleshooting.
- **Documentation:** Technical records sufficient for another student or researcher to understand and continue the work.
- **Collaboration:** Effective technical communication and coordination with CET students, faculty, Semantic Engine developers, and other SAR collaborators.
- **Professional Practice:** Dependability, organization, time management, version control, communication, and responsible handling of technical infrastructure.
- **Critical Assessment:** Accurate identification of limitations, failures, unresolved questions, and future development requirements.

## 17. Professional and Technical Competencies

The practicum may develop competencies including: systems integration and signal-flow analysis; sensor acquisition and embedded-system interfaces; Arduino/ESP32 and related acquisition pathways; OSC and network communication; TouchDesigner and QLab integration; semantic-system interfaces; hardware/software integration; mounting, power, enclosure, and physical-interface standards; API and protocol design; realtime media systems; testing, validation, debugging, and fault handling; technical documentation and version control; cross-disciplinary technical communication and collaborative development.

## 18. Expected Outcome

The intended outcome is not a single finished device or application. The internship should leave SAR with a more coherent, observable, reusable, and extensible integration infrastructure.

At completion, Gabriel should have substantial practical experience working across physical sensing, embedded acquisition, network communication, OSC, TouchDesigner, semantic computation, and theatrical show control. More importantly, the resulting standards, interfaces, components, test systems, and documentation should make it easier for future CET students, Entertainment Technology students, CHI researchers, and other collaborators to extend the Self-Aware Room without rebuilding its integration logic for every new device.

**Target progression: individual prototypes and one-off connections -> modular sensor nodes -> standardized communication -> observable processing -> semantic interpretation -> controlled responsive-media behavior**

## 19. Working Approval

This Statement of Work establishes the intended scope of the internship while allowing specific technical priorities and final deliverables to evolve in response to SAR development needs. Material changes in scope should be discussed between the intern and faculty supervisor and reflected in the project documentation.
