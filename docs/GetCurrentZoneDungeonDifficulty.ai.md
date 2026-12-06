+++
title = "GetCurrentZoneDungeonDifficulty"
api_version = "101051"
category = "General"
+++

# GetCurrentZoneDungeonDifficulty

Returns the difficulty of the dungeon in the current zone.

## Signature

```lua
GetCurrentZoneDungeonDifficulty()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isVeteranDifficulty | [DungeonDifficulty|#DungeonDifficulty] | The difficulty of the dungeon in the current zone. |

## Example

```lua
local difficulty = GetCurrentZoneDungeonDifficulty()
