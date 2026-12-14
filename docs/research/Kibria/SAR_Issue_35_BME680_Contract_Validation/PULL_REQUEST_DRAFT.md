Title: BME680 contract validation for issue 35

This PR tests the candidate object model from #23 and the UID proposal from #22 with real BME680 readings, for #35. It is a prototype for review, not a proposed policy.

I used the 11 frames recorded from the sensor node on November 11. The recording includes a node reboot, so frame identity after a restart could be tested with real data. Cases the recording does not have, like an unstable gas heater or a second device, are built in the tests from a copy of a real frame and are marked as synthetic.

For the prototype I chose one acquisition observation per frame that keeps the full reading, plus one measurement observation per measured property, each on its own stream. The measurements point back to their acquisition, so each reading can be used on its own and the four readings can still be grouped back together. The device details come from a registry file, not from a new class, so another multi property sensor only needs a new registry entry. The report also describes the other options I considered and why I did not pick them.

The prototype imports sar_core with the workflow in D04.02, running from the repository root with PYTHONPATH set to src. One blocker for #33 is that sar_core needs Python 3.10 or newer, and the default Python on macOS is 3.9.

All 11 frames map to 55 observations and all of them pass the shared L1 stage. There are 28 tests and all pass. Five of them describe current sar_core behavior that this work exposed. The edge frame class requires audio fields for every modality. The fallback frame id repeats after a node reboot. L1 backfills the capture time from processing time instead of receipt time. Payload keys can override frame fields. Object ids are UUIDv4 while D02.01 asks for UUIDv7.

For #22, one sensor UID with four stream ids fits the BME680 well. The main mismatch is that the node sends one frame with one source id for all four properties, so the per property stream ids can only be assigned at ingest from the registry. The node also cannot know when a breakout is replaced, so the registry needs time based lookup. The per boot session id the node already sends works as the restart safe epoch that #22 leaves for later.

For #23, the common object fields were enough with no new classes. There is no field for the role of an observation, so acquisition and measurement are marked in the payload for now. Profile and schema versions are not represented anywhere.

For #26, I suggest making the session id required and sending the static settings only on startup frames instead of in every frame.

For #31, the report fills in the decision table for the BME680 case only. It does not settle the other devices.

The report, the field crosswalk with 47 fields, and the list of open decisions are in the research folder under my name. The prototype is in sar_apps and the tests and fixtures are in the new tests folder. To run the tests, use PYTHONPATH=src python3 -m unittest discover -s tests -v from the repository root.

Refs #35. Related to #22, #23, #26, #31 and #33.
