+++
title = "GetAdventureZoneFactionReputation"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetAdventureZoneFactionReputation

Returns the reputation score for a specific adventure zone faction.

## Signature

```lua
GetAdventureZoneFactionReputation([AdventureZoneFaction|#AdventureZoneFaction] faction)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| faction | [AdventureZoneFaction|#AdventureZoneFaction] | The adventure zone faction to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| factionReputation | integer | The reputation score for the specified faction. |

## Example

```lua
local reputation = GetAdventureZoneFactionReputation(ADVENTURE_ZONE_FACTION_DAGGERFALL_COAST)
print(reputation)
