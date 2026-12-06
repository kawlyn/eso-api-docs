+++
title = "GetChapterPreOrdereRewardInfo"
api_version = "101051"
category = "General"
+++

# GetChapterPreOrdereRewardInfo

Retrieves information about pre-order rewards for a specific chapter upgrade, including the market product ID and whether the reward is standard or a collector's edition item.

## Signature

```lua
GetChapterPreOrdereRewardInfo(chapterUpgradeId, index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| chapterUpgradeId | integer | The ID of the chapter upgrade. |
| index | luaindex | The index of the reward to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| marketProductId | integer | The market product ID of the reward. |
| isStandardReward | bool | True if the reward is a standard pre-order reward. |
| isCollectorsReward | bool | True if the reward is a collector's edition pre-order reward. |

## Example

No examples found in call sites.
