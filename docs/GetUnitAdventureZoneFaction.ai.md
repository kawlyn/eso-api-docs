+++
title = "GetUnitAdventureZoneFaction"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetUnitAdventureZoneFaction

Returns the adventure zone faction for a specified unit.

## Signature

```lua
GetUnitAdventureZoneFaction(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag of the unit to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| adventureZoneFaction | [AdventureZoneFaction] | The adventure zone faction of the specified unit. |

## Example

```lua
local faction = GetUnitAdventureZoneFaction("player")
if faction == ADVENTURE_ZONE_FACTION_NONE then
    self.playerFactionIndicator:SetHidden(true)
else
    self.playerFactionIndicator:SetHidden(false)
end
