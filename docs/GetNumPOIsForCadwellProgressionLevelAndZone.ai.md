+++
title = "GetNumPOIsForCadwellProgressionLevelAndZone"
api_version = "101051"
category = "General"
+++

# GetNumPOIsForCadwellProgressionLevelAndZone

Returns the number of Points of Interest (POIs) for a specific Cadwell progression level and zone index.

## Signature

```lua
GetNumPOIsForCadwellProgressionLevelAndZone(*[CadwellProgressionLevel|#CadwellProgressionLevel]* _cadwellProgressionLevel_, *luaindex* _zoneIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| cadwellProgressionLevel | CadwellProgressionLevel | The Cadwell progression level. |
| zoneIndex | luaindex | The index of the zone. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numPOIs | integer | The number of POIs for the specified level and zone. |

## Example

```lua
local numObjectives = GetNumPOIsForCadwellProgressionLevelAndZone(progressionLevel, zoneIndex)
