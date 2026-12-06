+++
title = "GetUnitOverlandDifficulty"
api_version = "101051"
category = "General"
+++

# GetUnitOverlandDifficulty

Returns the overland difficulty type for the specified unit tag.

## Signature

```lua
GetUnitOverlandDifficulty(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag of the target unit. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| overlandDifficultyType | OverlandDifficultyType | The overland difficulty type of the unit. |

## Example

```lua
local difficulty = GetUnitOverlandDifficulty("player")
