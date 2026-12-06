+++
title = "GetActiveCompanionLevelInfo"
api_version = "101051"
category = "General"
+++

# GetActiveCompanionLevelInfo

Returns the companion's current level and the amount of experience the companion has earned at that level.

## Signature

```lua
GetActiveCompanionLevelInfo()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| level | integer | The companion's current level. |
| currentExperience | integer | The amount of experience the companion has earned at the current level. |

## Example

```lua
local level, currentXpInLevel = GetActiveCompanionLevelInfo()
