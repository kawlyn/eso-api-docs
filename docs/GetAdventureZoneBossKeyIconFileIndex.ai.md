+++
title = "GetAdventureZoneBossKeyIconFileIndex"
api_version = "101051"
category = "General"
+++

# GetAdventureZoneBossKeyIconFileIndex

Returns the texture file index for the key icon of a specific adventure zone boss.

## Signature

```lua
GetAdventureZoneBossKeyIconFileIndex(*[AdventureZoneBoss|#AdventureZoneBoss]* _boss_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| boss | AdventureZoneBoss | The adventure zone boss object. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| fileIndex | textureName | The texture file index for the boss's key icon. |

## Example

```lua
local iconIndex = GetAdventureZoneBossKeyIconFileIndex(boss)
