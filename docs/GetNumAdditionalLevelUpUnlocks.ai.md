+++
title = "GetNumAdditionalLevelUpUnlocks"
api_version = "101051"
category = "General"
+++

# GetNumAdditionalLevelUpUnlocks

Returns the number of additional level-up unlocks available for a specific level.

## Signature

```lua
GetNumAdditionalLevelUpUnlocks(*integer* _level_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| level | integer | The level to check for additional unlocks. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numAdditionalUnlocks | integer | The number of additional level-up unlocks. |

## Example

```lua
local level = 50
local numAdditionalUnlocks = GetNumAdditionalLevelUpUnlocks(level)
