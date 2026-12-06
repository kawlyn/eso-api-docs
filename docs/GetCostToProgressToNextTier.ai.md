+++
title = "GetCostToProgressToNextTier"
api_version = "101051"
category = "General"
+++

# GetCostToProgressToNextTier

Returns the cost required to progress from a specific tier to the next tier in a reward track.

## Signature

```lua
GetCostToProgressToNextTier(*integer* _rewardTrackId_, *luaindex* _tierIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardTrackId | integer | The ID of the reward track. |
| tierIndex | luaindex | The index of the tier to progress from. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| costToProgress | integer | The cost required to progress to the next tier. |

## Example

```lua
local cost = GetCostToProgressToNextTier(1, 5)
print(cost)
