+++
title = "GetUnitDifficulty"
api_version = "101051"
category = "General"
+++

# GetUnitDifficulty

Returns the difficulty level of the specified unit.

## Signature

```lua
GetUnitDifficulty(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag of the target unit. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| difficult | UIMonsterDifficulty | The difficulty level of the unit. |

## Example

```lua
local difficulty = GetUnitDifficulty("player")
