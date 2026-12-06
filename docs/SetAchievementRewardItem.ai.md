+++
title = "SetAchievementRewardItem"
api_version = "101051"
category = "General"
+++

# SetAchievementRewardItem

Sets the achievement reward item information for a tooltip.

## Signature

```lua
SetAchievementRewardItem(*integer* _achievementId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| achievementId | integer | The ID of the achievement. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ItemTooltip:SetAchievementRewardItem(inventorySlot.achievement.achievementId, inventorySlot.rewardIndex)
