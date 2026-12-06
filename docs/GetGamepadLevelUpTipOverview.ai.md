+++
title = "GetGamepadLevelUpTipOverview"
api_version = "101051"
category = "General"
+++

# GetGamepadLevelUpTipOverview

Returns a string overview for the level-up tip tooltip.

## Signature

```lua
GetGamepadLevelUpTipOverview(*integer* _level_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| level | integer | The level number to get the overview for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| tipOverview | string | The overview text for the level-up tip. |

## Example

```lua
local overview = GetGamepadLevelUpTipOverview(self.rewardLevel)
