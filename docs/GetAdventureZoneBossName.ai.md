+++
title = "GetAdventureZoneBossName"
api_version = "101051"
category = "General"
+++

# GetAdventureZoneBossName

Returns the name of the specified adventure zone boss.

## Signature

```lua
GetAdventureZoneBossName(*[AdventureZoneBoss|#AdventureZoneBoss]* _boss_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| boss | AdventureZoneBoss|#AdventureZoneBoss | The adventure zone boss to get the name for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| bossName | string | The name of the adventure zone boss. |

## Example

```lua
local boss = GetFirstBossInAdventureZone(ADVENTURE_ZONE_ID)
local bossName = GetAdventureZoneBossName(boss)
d(bossName)
