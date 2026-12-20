# CHI Documentation Style Guide, Draft v0.1

Gabriel A. Aguilar. December 2026.



Status: draft for review by the Center's leads. It writes down the conventions I used for every SAR document and patch this semester, so the next student can follow them without asking. OSC naming follows the SAR OSC Command Ruleset in Section 5.


### B.1 Technical reports

1. Series line in small capitals, then a centered title (*SAR Integration Test NN: What Was Tested*) and an italic subtitle.
2. Author, affiliation (Center for Holistic Integration (CHI), Self-Aware Room (SAR); CUNY New York City College of Technology) and date.
3. Abstract that opens on the main result, then a Keywords line.
4. Numbered sections: 1 Introduction with numbered success criteria; 2 Materials and Methods with an equipment table, network settings and a numbered procedure; 3 Results against the criteria; 4 Discussion with an issues table (Issue, Cause, Resolution), limitations and implications for the SAR standard; 5 Conclusion and Future Work.
5. Every screenshot is a numbered figure with a caption below it; every table is numbered with a caption above it.
6. Acknowledgments that disclose AI assistance, then APA references.


### B.2 Journals

Title (*CHI Internship Journal N*), name, the Statement of Work areas covered, one to three paragraphs in the first person on what was done, why it matters to SAR, what was hard and the open question carried forward, then a final line: *Hours: X*.


### B.3 Files, folders and repositories

- Name files *Project_Thing_Initials* (for example, OSCExperimentThreeWay_GAA.toe); never use spaces in names that code will read.
- Every TouchDesigner project uses relative paths to its media (for example, ../01_Assets/ShadowPuppets/), so it runs from any clone.
- Repository folders follow the SAR pattern: 00_Documentation, 01_Assets, 02_Patches, with a README in each.
- Keep superseded versions in an archive folder rather than deleting them; name versions with a numeric suffix.


### B.4 Setup notes every report should repeat

- QLab: in Workspace Settings, OSC Access, check View before Edit, or incoming OSC is ignored without a warning.
- Use a dedicated Ethernet subnet with no gateway (192.168.10.0/24) for show traffic, and leave Wi-Fi on its own subnet.
- In TouchDesigner, write callback functions from the Textport or a text file, not by pasting multi-line code into a DAT editor.
