+++
title = "GetRewardInfoForLevel"
api_version = "101051"
category = "General"
+++

# GetRewardInfoForLevel

Returns the reward ID and quantity for a specific reward index at a given level.

## Signature

```lua
GetRewardInfoForLevel(*integer* _level_, *luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| level | integer | The level to query. |
| index | luaindex | The index of the reward within the level. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardId | integer | The ID of the reward. |
| quantity | integer | The quantity of the reward. |

## Example

```lua
local level = 50
local numRewards = GetNumRewardsForLevel(level)
for i = 1, numRewards do
    local rewardId, quantity = GetRewardInfoForLevel(level, i)
    print(rewardId, quantity)
end
