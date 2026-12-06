+++
title = "GetNumZonesForCadwellProgressionLevel"
api_version = "101051"
category = "General"
+++

# GetNumZonesForCadwellProgressionLevel

Returns the number of zones associated with the specified Cadwell progression level.

## Signature

```lua
GetNumZonesForCadwellProgressionLevel(*[CadwellProgressionLevel|#CadwellProgressionLevel]* _cadwellProgressionLevel_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| cadwellProgressionLevel | CadwellProgressionLevel | The progression level (e.g., Silver or Gold). |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numZones | integer | The number of zones for the specified progression level. |

## Example

```lua
local progressionLevel = CADWELL_PROGRESSION_LEVEL_SILVER
local numZones = GetNumZonesForCadwellProgressionLevel(progressionLevel)
print("Number of zones: " .. numZones)
