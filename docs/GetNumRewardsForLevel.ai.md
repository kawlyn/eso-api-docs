+++
title = "GetNumRewardsForLevel"
api_version = "101051"
category = "General"
+++

# GetNumRewardsForLevel

Returns the number of rewards available for a specific level.

## Signature

```lua
GetNumRewardsForLevel(*integer* _level_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| level | integer | The level to check for rewards. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numRewards | integer | The number of rewards available for the specified level. |

## Example

```lua
local numRewards = GetNumRewardsForLevel(50)
for i = 1, numRewards do
    print("Reward available")
end
