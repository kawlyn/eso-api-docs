+++
title = "GetRewardType"
api_version = "101051"
category = "General"
+++

# GetRewardType

Returns the type of a reward entry based on the provided reward ID.

## Signature

```lua
GetRewardType(*integer* _rewardId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardId | integer | The ID of the reward entry. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardType | [RewardEntryType](#RewardEntryType):nilable | The type of the reward entry. |

## Example

```lua
local rewardType = rewardData:GetRewardType()
if rewardType == REWARD_ENTRY_TYPE_REWARD_LIST then
    -- Logic for reward list
end
