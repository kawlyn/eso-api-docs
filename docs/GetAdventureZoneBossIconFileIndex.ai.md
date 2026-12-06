+++
title = "GetAdventureZoneBossIconFileIndex"
api_version = "101051"
category = "General"
+++

# GetAdventureZoneBossIconFileIndex

Returns the file index of the icon texture for an adventure zone boss.

## Signature

```lua
GetAdventureZoneBossIconFileIndex(*[AdventureZoneBoss|#AdventureZoneBoss]* _boss_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| boss | AdventureZoneBoss | The adventure zone boss object. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| fileIndex | textureName | The file index of the boss icon texture. |

## Example

```lua
local bossIcon = GetAdventureZoneBossIconFileIndex(boss)
bossIconControl:SetTexture(bossIcon)
