+++
title = "GetUpcomingLevelUpRewardLevel"
api_version = "101051"
category = "General"
+++

# GetUpcomingLevelUpRewardLevel

Returns the integer level for which the next level-up reward is available.

## Signature

```lua
GetUpcomingLevelUpRewardLevel()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| level | integer:nilable | The integer level for which the next level-up reward is available. |

## Example

```lua
local upcomingLevel = GetUpcomingLevelUpRewardLevel()
