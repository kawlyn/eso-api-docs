+++
title = "GetCrownCrateRewardStackCount"
api_version = "101051"
category = "General"
+++

# GetCrownCrateRewardStackCount

Returns the stack count of a specific reward in a Crown Crate.

## Signature

```lua
GetCrownCrateRewardStackCount(*luaindex* _rewardIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardIndex | luaindex | Index of the reward in the crate. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| stackCount | integer | The stack count of the reward. |

## Example

```lua
local rewardIndex = 1
local stackCount = GetCrownCrateRewardStackCount(rewardIndex)
