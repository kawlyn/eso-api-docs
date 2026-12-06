+++
title = "GetTimedActivityRewardInfo"
api_version = "101051"
category = "General"
+++

# GetTimedActivityRewardInfo

Returns the ID and quantity of a specific reward for a timed activity based on the provided indices.

## Signature

```lua
GetTimedActivityRewardInfo(luaindex index, luaindex rewardIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the timed activity. |
| rewardIndex | luaindex | The index of the specific reward within the activity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardId | integer | The ID of the reward. |
| quantity | integer | The quantity of the reward. |

## Example

```lua
local rewardId, rewardQuantity = GetTimedActivityRewardInfo(activityIndex, rewardIndex)
