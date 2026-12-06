+++
title = "IsPreviewingReward"
api_version = "101051"
category = "General"
+++

# IsPreviewingReward

Checks whether a specific reward is currently being previewed.

## Signature

```lua
IsPreviewingReward(*integer* _rewardId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardId | integer | The ID of the reward to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isPreviewing | bool | True if the reward is currently being previewed, otherwise false. |

## Example

```lua
local isPreviewing = IsPreviewingReward(rewardId)
