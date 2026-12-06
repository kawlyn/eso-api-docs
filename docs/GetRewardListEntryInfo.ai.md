+++
title = "GetRewardListEntryInfo"
api_version = "101051"
category = "General"
+++

# GetRewardListEntryInfo

Retrieves the definition ID, type, and quantity of a specific entry within a reward list.

## Signature

```lua
GetRewardListEntryInfo(*integer* _rewardListId_, *luaindex* _listIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardListId | integer | The ID of the reward list. |
| listIndex | luaindex | The index of the entry within the list. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardDefId | integer | The definition ID of the reward. |
| rewardType | [RewardEntryType](#RewardEntryType):nilable | The type of the reward entry. |
| quantity | integer | The quantity of the reward. |

## Example

```lua
local numRewards = GetNumRewardListEntries(rewardListId)
for rewardIndex = 1, numRewards do
    local rewardId, entryType, quantity = GetRewardListEntryInfo(rewardListId, rewardIndex)
    print(rewardId, entryType, quantity)
end
