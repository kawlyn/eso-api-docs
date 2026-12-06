+++
title = "GetNumSieges"
api_version = "101051"
category = "General"
+++

# GetNumSieges

Returns the number of siege weapons at a specific keep for a specific alliance.

## Signature

```lua
GetNumSieges(integer keepId, [BattlegroundQueryContextType|#BattlegroundQueryContextType] battlegroundContext, integer alliance)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep. |
| battlegroundContext | [BattlegroundQueryContextType|#BattlegroundQueryContextType] | The context type for the battleground query. |
| alliance | integer | The alliance ID to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numSieges | integer | The number of siege weapons. |

## Example

```lua
local numPlayerSiegeWeapons = GetNumSieges(keepId, battlegroundContext, playerAlliance)
