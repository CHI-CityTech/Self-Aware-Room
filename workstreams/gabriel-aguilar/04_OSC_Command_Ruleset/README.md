# SAR OSC Command Ruleset

- [SAR_OSC_Command_Ruleset_v1.0.md](SAR_OSC_Command_Ruleset_v1.0.md): the address grammar `/sar/<system>/<software>/<process>/<action>/<index>`, flags, actions, rules, validation pattern and starter library.
- [validate_sar_osc.py](validate_sar_osc.py): checks addresses against the ruleset's pattern.

Status: written for review. Only the clip-select path (`/sar/video/td/clipswitch/select/0`, tested as `/sar/media/clip/index`) has been tested end to end.
