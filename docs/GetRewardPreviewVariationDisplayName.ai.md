+++
title = "GetRewardPreviewVariationDisplayName"
api_version = "101051"
category = "General"
+++

# GetRewardPreviewVariationDisplayName

Returns the display name of a specific variation for a given reward ID.

## Signature

```lua
GetRewardPreviewVariationDisplayName(*integer* _rewardId_, *luaindex* _variation_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| rewardId | integer | The ID of the reward item. |
| variation | luaindex | The index of the variation. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| displayName | string | The display name of the variation. |

## Example

```lua
local variationName = GetRewardPreviewVariationDisplayName(rewardId, variation)
