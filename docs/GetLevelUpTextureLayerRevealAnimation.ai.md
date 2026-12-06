+++
title = "GetLevelUpTextureLayerRevealAnimation"
api_version = "101051"
category = "General"
+++

# GetLevelUpTextureLayerRevealAnimation

Retrieves the ID of a specific texture layer reveal animation for a given level and index.

## Signature

```lua
GetLevelUpTextureLayerRevealAnimation(*integer* _level_, *luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| level | integer | The player level to query. |
| index | luaindex | The index of the animation to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| animationId | integer | The ID of the texture layer reveal animation. |

## Example

```lua
local numTextureLayerRevealAnimations = GetNumLevelUpTextureLayerRevealAnimations(level)
for i = 1, numTextureLayerRevealAnimations do
    local animationId = GetLevelUpTextureLayerRevealAnimation(level, i)
end
