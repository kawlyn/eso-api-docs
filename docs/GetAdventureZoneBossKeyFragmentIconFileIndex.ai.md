+++
title = "GetAdventureZoneBossKeyFragmentIconFileIndex"
api_version = "101051"
category = "General"
+++

# GetAdventureZoneBossKeyFragmentIconFileIndex

Returns the texture file index for the icon of a boss's key fragment.

## Signature

```lua
GetAdventureZoneBossKeyFragmentIconFileIndex(*[AdventureZoneBoss|#AdventureZoneBoss]* _boss_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| boss | AdventureZoneBoss | The boss to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| fileIndex | textureName | The texture file index for the boss's key fragment icon. |

## Example

```lua
local bossIcon = bossState == ADVENTURE_ZONE_BOSS_STATE_DEFEATED and GetAdventureZoneBossKeyFragmentIconFileIndex(boss) or GetAdventureZoneBossIconFileIndex(boss)
