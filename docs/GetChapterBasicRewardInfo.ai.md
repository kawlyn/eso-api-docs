+++
title = "GetChapterBasicRewardInfo"
api_version = "101051"
category = "General"
+++

# GetChapterBasicRewardInfo

Retrieves basic information about a specific chapter upgrade reward.

## Signature

```lua
GetChapterBasicRewardInfo(*integer* _chapterUpgradeId_, *luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| chapterUpgradeId | integer | Identifies the chapter upgrade. |
| index | luaindex | Index of the reward item. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| marketProductId | integer | The ID of the market product. |
| isStandardReward | bool | True if the reward is standard. |
| isCollectorsReward | bool | True if the reward is a collector's edition item. |

## Example

No examples found in call sites.
