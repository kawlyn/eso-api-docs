+++
title = "SetFloatingMarkerInfo"
api_version = "101051"
category = "General"
+++

# SetFloatingMarkerInfo

Configures the visual properties of floating markers on the map for a specific pin type, including size, texture paths, and pulsing behavior.

## Signature

```lua
SetFloatingMarkerInfo(*[MapDisplayPinType|#MapDisplayPinType]* _markerType_, *number* _size_, *string* _primaryTexturePath_, *string* _secondaryTexturePath_, *bool* _primaryPulses_, *bool* _secondaryPulses_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| markerType | [MapDisplayPinType|#MapDisplayPinType] | The type of map pin to configure. |
| size | number | The size of the marker. |
| primaryTexturePath | string | The path to the primary texture file. |
| secondaryTexturePath | string | The path to the secondary texture file. |
| primaryPulses | bool | Whether the primary texture pulses. |
| secondaryPulses | bool | Whether the secondary texture pulses. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetFloatingMarkerInfo(MAP_PIN_TYPE_ASSISTED_QUEST_CONDITION, 32, "EsoUI/Art/FloatingMarkers/quest_icon_assisted.dds", "EsoUI/Art/FloatingMarkers/quest_icon_door_assisted.dds")
