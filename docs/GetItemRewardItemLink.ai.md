+++
title = "GetItemRewardItemLink"
api_version = "101051"
category = "General"
+++

# GetItemRewardItemLink

Generates an item link string for a specific reward entry based on the provided ID and quantity.

## Signature

```lua
GetItemRewardItemLink(*integer* _rewardId_, *integer* _quantity_, *[RewardDisplayFlags|#RewardDisplayFlags]* _displayFlags_, *[LinkStyle|#LinkStyle]* _linkStyle_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardId | integer | The ID of the reward entry. |
| quantity | integer | The quantity of the item. |
| displayFlags | RewardDisplayFlags | Flags to control how the item is displayed in the link. |
| linkStyle | LinkStyle | The style of the link to generate. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| link | string | The item link string for the reward. |

## Example

```lua
local itemLink = GetItemRewardItemLink(rewardId, quantity, displayFlags)
