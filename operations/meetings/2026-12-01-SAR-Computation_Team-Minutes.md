## Quick recap

This meeting focused on reviewing the current status of SAR (Self-Aware Room) projects and discussing the integration of sensor code into the shared source library. Professor David led a discussion with Jabber and Sunima about their progress on environmental sensors, particularly the BME680 sensor that Jabber successfully assembled and tested. The team reviewed how to properly organize code in the GitHub repository, with David emphasizing the need to use the shared class library defined by Kazi Nomani rather than creating separate implementations. They discussed the differences between event-based and streaming data objects, and the need to standardize how sensors are classified and integrated into the system. Sunima presented her work on keyboard text prediction using the data object library, while Jabber demonstrated his physical BME680 sensor setup and discussed potential future work using gyroscope sensors for game controller applications. The conversation ended with discussions about accessing additional sensors from the project inventory and maintaining regular check-ins on Tuesdays at 2:30.

## Next steps

### David

- [Build new GitHub issues for the team to reconcile their code with the shared class libraries and define the differences between event-based, streaming, and intermediate data objects.](https://tasks.zoom.us?meetingId=0BY0OrGWQtCFE9wU1J44nw%3D%3D&stepId=0eeeff6e-edc7-11f1-b0d0-f2e7f0aab65f)
- [Clean up the project board and ensure all relevant issues are assigned and tracked.](https://tasks.zoom.us?meetingId=0BY0OrGWQtCFE9wU1J44nw%3D%3D&stepId=0eef0644-edc7-11f1-b0d0-f2e7f0aab65f)
- [Order evaluation units for any sensors Sunima chooses from the inventory list if only the raw sensor chip is available.](https://tasks.zoom.us?meetingId=0BY0OrGWQtCFE9wU1J44nw%3D%3D&stepId=0eef0a54-edc7-11f1-b0d0-f2e7f0aab65f)

### Jabber

- [Move his sensor-related research and documentation into a folder with his name under `Docs/Research`.](https://tasks.zoom.us?meetingId=0BY0OrGWQtCFE9wU1J44nw%3D%3D&stepId=0eeee9ac-edc7-11f1-b0d0-f2e7f0aab65f)
- [Print a new 3D casing for the BME680 sensor to address the heat problem by orienting the sensor away from the USB.](https://tasks.zoom.us?meetingId=0BY0OrGWQtCFE9wU1J44nw%3D%3D&stepId=0eeeef74-edc7-11f1-b0d0-f2e7f0aab65f)
- [Investigate using the MPU6050/BNO055 gyroscope for the universal controller and consider if the phone's built-in gyroscope can be used as a controller.](https://tasks.zoom.us?meetingId=0BY0OrGWQtCFE9wU1J44nw%3D%3D&stepId=0eeef438-edc7-11f1-b0d0-f2e7f0aab65f)
- [Test the new ESP32 boards arriving today and let David know if they work.](https://tasks.zoom.us?meetingId=0BY0OrGWQtCFE9wU1J44nw%3D%3D&stepId=0eeef9a6-edc7-11f1-b0d0-f2e7f0aab65f)

### Sunima

- [Create a folder with her name in `Docs/Research` and move all her research materials, including the rough sketch of UML diagrams, into that folder.](https://tasks.zoom.us?meetingId=0BY0OrGWQtCFE9wU1J44nw%3D%3D&stepId=0eeec238-edc7-11f1-b0d0-f2e7f0aab65f)
- [Link the documentation for the keyboard text predictor to issue 16 in GitHub.](https://tasks.zoom.us?meetingId=0BY0OrGWQtCFE9wU1J44nw%3D%3D&stepId=0eeed002-edc7-11f1-b0d0-f2e7f0aab65f)
- [Review the object model proposal (issue 23) and the class libraries in `source/core/contracts` to see if her keyboard text predictor code can be adapted to use the shared base classes.](https://tasks.zoom.us?meetingId=0BY0OrGWQtCFE9wU1J44nw%3D%3D&stepId=0eeed73c-edc7-11f1-b0d0-f2e7f0aab65f)
- [Move her keyboard text predictor code into the `source` library so other team members can pull and use it.](https://tasks.zoom.us?meetingId=0BY0OrGWQtCFE9wU1J44nw%3D%3D&stepId=0eeedda4-edc7-11f1-b0d0-f2e7f0aab65f)
- [Complete the three UML diagrams (component and sequence diagrams) for the L-series/stage handoff and commit them to the research folder.](https://tasks.zoom.us?meetingId=0BY0OrGWQtCFE9wU1J44nw%3D%3D&stepId=0eeee39e-edc7-11f1-b0d0-f2e7f0aab65f)

## Summary

### Project Updates and Storage Solutions

David led a meeting to discuss project updates and storage solutions for their codebase. He noted that Nomani's work was on a forked site rather than a clone, and emphasized the need to standardize class libraries and documentation. The team, including Sunima who joined late, planned to review the current SAR room setup to address issues, determine responsibilities, and decide whether certain elements were obsolete or needed modification.

### Keyboard Proof of Concept Merge

David and Sunima discussed merging a pull request for a keyboard proof of concept project. They located the code in the SAR apps section and successfully merged it, with the changes now appearing in issue 16. The discussion concluded with guidance that Sunima should create a folder with her name in the Self-Aware Room Docs Research section to organize her work before it gets moved to other locations.

### Keyboard Text Predictor Implementation Discussion

David and Sunima discussed the implementation of a keyboard text predictor using data objects. They aligned on keeping the core text parser simple and event-based, without built-in timeout functionality, as this should be handled at a higher level. David explained that different exit conditions for keystrokes (single key, space/punctuation, or return) should be the primary focus rather than implementing timeouts within the basic text parser.

### Event-Triggered Structure Implementation Discussion

David and Jabber discussed the implementation of event-triggered structures in their code, focusing on shared class libraries and data objects. They identified the need to subclass or build interface contracts using a base abstract class for event-based data handling. David suggested organizing the code by separating global class libraries from SAR-specific data classes and proposed adding "SAR" notation to identify custom data classes. They also discussed assembling basic data classes using shared classes to ensure consistency between their codes.

### Code Library Implementation Review

David assigned the team to review the code and class libraries defined in the contracts to ensure consistent implementation across teams. He specifically tasked Sunima with integrating their code into the source repository so others can use it correctly. The goal is to reconcile class libraries and establish a well-defined object model, with David noting that while early in implementation, there is time to adjust approaches if needed.

### Data Objects Implementation Discussion

David and Jabber discussed the implementation of data objects and libraries, focusing on whether streaming or event-based data objects would be more suitable. David asked Jabber to explore using existing libraries in the source repository and generate code that can work with basic data objects. They also reviewed open issues in the Self-Aware Room repository, confirming that one task had been completed and merged, and noted they had 15 issues remaining to evaluate.

### GitHub Documentation and Sensor Board

David and Sunima discussed the need to document their work in GitHub, with David suggesting that Sunima organize her research in a dedicated folder and link it to relevant issues. Jabber presented a sensor board he had assembled, demonstrating its functionality and addressing previous technical issues. David inquired about the time and cost involved in assembling the board, with Jabber indicating that while it took some time initially, he could now assemble it more efficiently and potentially cheaper than buying pre-assembled parts.

### Sensor Testing and System Design

David discussed the approach for testing sensors by placing them next to each other and monitoring for deviations, particularly regarding heat buildup. He raised a question about whether to treat multiple sensor streams as a single sensor or separate them, noting this decision would impact the overall system design. The team also discussed consolidating multiple sensors onto a single board using the ESP32, though David emphasized the need to maintain flexibility for individual sensors. Sunima confirmed they are working on class diagrams for the L0 level, which David identified as important for defining abstract parent classes and inheritance structures for the L-series system.

### Event vs Streaming Data Overview

David explained the difference between event-based and streaming data, using music and keyboard input as examples to illustrate how events are discrete actions while streaming involves continuous data flow. He discussed the importance of distinguishing between raw data that requires further interpretation and already interpreted data, using temperature measurement and speed of temperature change as examples. The discussion ended with David offering to move on to different sensor types but encouraging the participants to focus on areas most beneficial to their learning.

### UML Charts and Controller Development

Sunima confirmed they are creating three different UML charts and will work on integrating Nomani's library into their code. David suggested investigating whether to use inheritance or interfaces for event-based and streaming data objects, and recommended exploring phone-based controllers using existing sensors like gyroscopes. Jabber presented his work on a universal controller using an MPU6050 gyroscope sensor instead of a camera, which David encouraged and suggested could potentially leverage existing phone sensors for broader participation.

### Sensor Options and Experimentation Discussion

David discussed sensor options with Jabber and Sunima, offering to provide evaluation units and sensors from SparkFun for experimentation. He mentioned having 10 of a specific sensor type (BN065) and showed Sunima how to access the inventory list in the project's Google Doc. The discussion covered various sensor types including motion sensors, microphones, and other MEMS devices, with David noting that while they can experiment with different sensors, some items like the LTR sensor are currently out of stock.

### Microphone Placement and ESP32 Discussion

David discussed microphone placement and triangulation techniques for their project, giving Sunima flexibility to explore interesting areas while also needing to test microphone data capture. The team agreed to maintain regular Tuesday check-ins at 2:30 PM, which will change in the new semester. Jabber confirmed they can use different types of ESP32 modules as long as they use the same operating system, and David offered to order additional modules based on Jabber's recommendations, with an invoice deadline of December 17th.
