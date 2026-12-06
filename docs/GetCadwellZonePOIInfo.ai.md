+++
title = "GetCadwellZonePOIInfo"
api_version = "101051"
category = "General"
+++

# GetCadwellZonePOIInfo

Retrieves information about a specific Point of Interest (POI) within a Cadwell progression zone.

## Signature

```lua
GetCadwellZonePOIInfo(*[CadwellProgressionLevel|#CadwellProgressionLevel]* _cadwellProgressionLevel_, *luaindex* _zoneIndex_, *luaindex* _poiIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| cadwellProgressionLevel | CadwellProgressionLevel | The Cadwell progression level to query. |
| zoneIndex | luaindex | The index of the zone. |
| poiIndex | luaindex | The index of the specific POI within the zone. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| poiName | string | The name of the POI. |
| poiOpeningText | string | The opening text associated with the POI. |
| poiClosingText | string | The closing text associated with the POI. |
| poiOrder | luaindex | The order of the POI. |
| discovered | bool | True if the POI has been discovered. |
| completed | bool | True if the POI has been completed. |

## Example

```lua
local name, openingText, closingText, order, discovered, completed = GetCadwellZonePOIInfo(CADWELL_PROGRESSION_LEVEL_SOUTHERN, 1, 1)
if completed then
    print("POI completed: " .. name)
end
