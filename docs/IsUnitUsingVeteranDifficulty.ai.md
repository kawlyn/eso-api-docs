+++
title = "IsUnitUsingVeteranDifficulty"
api_version = "101051"
category = "General"
+++

# IsUnitUsingVeteranDifficulty

Checks whether a specified unit is using the Veteran difficulty setting.

## Signature

```lua
IsUnitUsingVeteranDifficulty(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isVeteranDifficulty | bool | True if the unit is using Veteran difficulty, false otherwise. |

## Example

```lua
local isVeteran = IsUnitUsingVeteranDifficulty("player")
