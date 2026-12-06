+++
title = "GetUnitBattlegroundTeam"
api_version = "101051"
category = "General"
+++

# GetUnitBattlegroundTeam

Retrieves the battleground team associated with a specific unit tag.

## Signature

```lua
GetUnitBattlegroundTeam(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag of the unit to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| battlegroundTeam | [BattlegroundTeam] | The battleground team associated with the unit. |

## Example

```lua
local playerTeam = GetUnitBattlegroundTeam("player")
if owningAlliance == playerTeam then
    -- Logic for own team
end
