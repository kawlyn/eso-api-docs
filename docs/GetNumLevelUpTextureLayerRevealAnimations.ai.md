+++
title = "GetNumLevelUpTextureLayerRevealAnimations"
api_version = "101051"
category = "General"
+++

# GetNumLevelUpTextureLayerRevealAnimations

Returns the number of texture layer reveal animations available for a specific level.

## Signature

```lua
GetNumLevelUpTextureLayerRevealAnimations(*integer* _level_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| level | integer | The level to check for available animations. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numAnimations | integer | The number of texture layer reveal animations for the specified level. |

## Example

```lua
local level = 50
local numTextureLayerRevealAnimations = GetNumLevelUpTextureLayerRevealAnimations(level)
for i = 1, numTextureLayerRevealAnimations do
    local animationId = GetLevelUpTextureLayerRevealAnimation(level, i)
    -- Logic to apply animation
end
