+++
title = "GetLevelUpTextureLayerRevealAnimationsMinDuration"
api_version = "101051"
category = "General"
+++

# GetLevelUpTextureLayerRevealAnimationsMinDuration

Retrieves the minimum duration in milliseconds for texture layer reveal animations associated with a specific level.

## Signature

```lua
GetLevelUpTextureLayerRevealAnimationsMinDuration(*integer* _level_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| level | integer | The level for which to retrieve the minimum animation duration. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| minDurationMS | integer | The minimum duration in milliseconds for the texture layer reveal animations. |

## Example

```lua
local minDurationMS = GetLevelUpTextureLayerRevealAnimationsMinDuration(level)
