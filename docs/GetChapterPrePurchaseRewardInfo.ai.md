+++
title = "GetChapterPrePurchaseRewardInfo"
api_version = "101051"
category = "General"
+++

# GetChapterPrePurchaseRewardInfo

Returns information about the rewards available for pre-purchasing a specific chapter upgrade.

## Signature

```lua
GetChapterPrePurchaseRewardInfo(*integer* _chapterUpgradeId_, *luaindex* _index_)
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
| isStandardReward | bool | True if the reward is the standard pre-purchase reward. |
| isCollectorsReward | bool | True if the reward is the collectors edition pre-purchase reward. |

## Example

No examples found in call sites.
