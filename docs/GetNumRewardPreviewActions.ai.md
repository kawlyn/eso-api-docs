+++
title = "GetNumRewardPreviewActions"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetNumRewardPreviewActions

Returns the number of actions available for a specific reward variation.

## Signature

```lua
GetNumRewardPreviewActions(rewardId, variation)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardId | integer | The ID of the reward. |
| variation | luaindex | The index of the variation. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numActions | integer | The number of actions. |

## Example

```lua
local count = GetNumRewardPreviewActions(rewardId, variationIndex)
