+++
title = "GetNumRewardPreviewVariations"
api_version = "101051"
category = "General"
+++

# GetNumRewardPreviewVariations

Returns the number of variations available for a specific reward ID.

## Signature

```lua
GetNumRewardPreviewVariations(*integer* _rewardId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardId | integer | The ID of the reward. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numVariations | integer | The number of variations available for the reward. |

## Example

```lua
local numVariations = GetNumRewardPreviewVariations(rewardId)
