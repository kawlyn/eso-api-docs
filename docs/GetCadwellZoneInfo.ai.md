+++
title = "GetCadwellZoneInfo"
api_version = "101051"
category = "General"
+++

# GetCadwellZoneInfo

Retrieves the name, description, and order of a specific zone within Cadwell's progression level.

## Signature

```lua
GetCadwellZoneInfo(*[CadwellProgressionLevel|#CadwellProgressionLevel]* _cadwellProgressionLevel_, *luaindex* _zoneIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| cadwellProgressionLevel | CadwellProgressionLevel | The progression level (e.g., Cadwell's Silver or Gold). |
| zoneIndex | luaindex | The index of the zone. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| zoneName | string | The name of the zone. |
| zoneDescription | string | The description of the zone. |
| zoneOrder | luaindex | The order of the zone. |

## Example

```lua
local progressionLevel = CADDWELL_PROGRESSION_SILVER
local numZones = GetNumZonesForCadwellProgressionLevel(progressionLevel)

for zoneIndex = 1, numZones do
    local zoneName, zoneDescription, zoneOrder = GetCadwellZoneInfo(progressionLevel, zoneIndex)
    -- Use zoneName, zoneDescription, and zoneOrder
end
