+++
title = "GetNumKillLocationAllianceKills"
api_version = "101051"
category = "General"
+++

# GetNumKillLocationAllianceKills

Returns the number of kills for a specific alliance at a kill location.

## Signature

```lua
GetNumKillLocationAllianceKills(luaindex index, [Alliance|#Alliance] alliance)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the kill location. |
| alliance | [Alliance|#Alliance] | The alliance to check for kills. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numKills | integer | The number of kills for the specified alliance. |

## Example

```lua
local killLocationIndex = 1
local alliance = ALLIANCE_ALLIANCE
local numAllianceKills = GetNumKillLocationAllianceKills(killLocationIndex, alliance)
