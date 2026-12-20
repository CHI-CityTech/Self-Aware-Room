# TouchDesigner Patches and the Integration Layer

The patches themselves are in the video track: summer patches in [system/video/2026 Summer](../../../system/video/2026%20Summer) and [docs/video/CHI/02_Patches](../../../docs/video/CHI/02_Patches).

## 4. TouchDesigner Patches and the Integration Layer

The room's media layer is a set of TouchDesigner patches, kept in the repository under system/video/2026 Summer/02_Patches. I built the first ones during the summer fellowship and kept working in them this fall, because every integration test above lands in one of them. Each figure in this section is one of those patches; the captions say which work was summer work and which was internship work.

![Figure 1](../00_Final_Package/figures/threeway.jpg) ![Figure 1](../00_Final_Package/figures/projout.jpg)

*Figure 1. Left: OSCExperimentThreeWay, a Switch TOP bank in which eight Movie File In sources are selected by an incoming OSC index (summer, the ancestor of Test 01). Right: OSCINtoProjectorOUT, a complete path from an OSC In DAT to a projector output window.*

![Figure 2](../00_Final_Package/figures/kantan.jpg) ![Figure 2](../00_Final_Package/figures/acrylicode.jpg)

*Figure 2. Left: three KantanMapper containers, one per projector, each with its own source and output. Right: Acrylicode, a displacement study in which noise feeds a Displace TOP through a lookup.*

![Figure 3](../00_Final_Package/figures/puppet.jpg)

*Figure 3. PuppetMoving, the layered shadow puppet scene for the Blended Shadow Puppet Theatre. This fall I found its Movie File In TOPs pointing at a folder on my Desktop, so it only worked on my computer; I repointed them to relative paths (../01_Assets/ShadowPuppets/) so it now runs from any clone (Journal 9).*

Two pieces of integration-layer work came out of these patches. The first is the relative-path rule: a projection patch that only runs on the computer that built it is not infrastructure, so every TouchDesigner file now needs paths relative to its own folder (Appendix B). The second is outside control. For Aquila, QLab or any SAR service to steer TouchDesigner without hand-wiring every parameter, I researched OSCQuery, the standard that lets an application describe its own controls. TouchDesigner does not include it, and the community add-on, Manuel Mitasch's td-osc-query-server, only exposes parameters on a custom page. I wrote a do-it-yourself version (a Web Server DAT that lists parameters as JSON, and an OSC In DAT that treats the address as the operator path) but have not yet run it in our build. Exposing every parameter is not the goal; a show needs a curated set of named controls with safe ranges, which the ruleset in Section 5 defines.

**Open items.** A Window COMP in PuppetMoving (window2) points at a display that does not exist, and three patches in the repository (URCHIN_GAA, Scary Circle and Failed_Item_Display) are not yet documented.
