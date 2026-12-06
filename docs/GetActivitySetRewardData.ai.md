+++
title = "GetActivitySetRewardData"
api_version = "101051"
category = "General"
+++

# GetActivitySetRewardData

Returns reward data and experience reward for a specific activity set.

## Signature

```lua
GetActivitySetRewardData(*integer* _activitySetId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activitySetId | integer | The ID of the activity set to query for reward data. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardUIDataId | integer | The unique identifier for the reward UI data. |
| xpReward | integer | The experience reward amount. |

## Example

```lua
local rewardUIDataId, xpReward = GetActivitySetRewardData(activitySetId)
