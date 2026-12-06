+++
title = "GetRewardListIdFromReward"
api_version = "101051"
category = "General"
+++

# GetRewardListIdFromReward

Returns the ID of the reward list associated with the specified reward ID.

## Signature

```lua
GetRewardListIdFromReward(*integer* _rewardId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardId | integer | The ID of the reward to look up. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardListId | integer | The ID of the reward list containing the specified reward. |

## Example

```lua
local rewardListId = GetRewardListIdFromReward(rewardId)
local numRewards = GetNumRewardListEntries(rewardListId)
