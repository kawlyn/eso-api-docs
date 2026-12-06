+++
title = "CanPreviewReward"
api_version = "101051"
category = "General"
+++

# CanPreviewReward

Determines whether a reward with the specified ID can be previewed.

## Signature

```lua
CanPreviewReward(rewardId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardId | integer | The ID of the reward to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canPreview | bool | True if the reward can be previewed, false otherwise. |

## Example

```lua
local canPreview = CanPreviewReward(rewardId)
