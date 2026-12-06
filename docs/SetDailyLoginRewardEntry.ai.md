+++
title = "SetDailyLoginRewardEntry"
api_version = "101051"
category = "General"
+++

# SetDailyLoginRewardEntry

Sets the daily login reward entry data for the tooltip.

## Signature

```lua
SetDailyLoginRewardEntry(luaindex rewardIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardIndex | luaindex | The index of the daily login reward entry to display. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ItemTooltip:SetDailyLoginRewardEntry(mouseOverData.day)
