+++
title = "CanSmithingStyleBeUsedOnPattern"
api_version = "101051"
category = "General"
+++

# CanSmithingStyleBeUsedOnPattern

Checks if a specific smithing style can be applied to a pattern based on the provided material and quantity.

## Signature

```lua
CanSmithingStyleBeUsedOnPattern(*integer* _itemStyleId_, *luaindex* _patternIndex_, *luaindex* _materialIndex_, *integer* _materialQuantity_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| itemStyleId | integer | The ID of the smithing style. |
| patternIndex | luaindex | The index of the pattern. |
| materialIndex | luaindex | The index of the material. |
| materialQuantity | integer | The quantity of the material. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canBeUsed | bool | True if the style can be used, false otherwise. |
| levelRequirement | integer | The level requirement to use the style. |
| championPointsRequirement | integer | The champion point requirement to use the style. |

## Example

```lua
local itemStyleId = 1
local patternIndex = self:GetSelectedPatternIndex()
local materialIndex = patternData.materialData[1].materialIndex
local materialQuantity = patternData.materialData[1].min

local canBeUsed, levelRequirement, championPointsRequirement = CanSmithingStyleBeUsedOnPattern(itemStyleId, patternIndex, materialIndex, materialQuantity)
