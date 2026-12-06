+++
title = "GetItemGlyphMinLevels"
api_version = "101051"
category = "General"
+++

# GetItemGlyphMinLevels

Returns the minimum level and minimum champion points required to use a glyph found at the specified slot index in the specified bag.

## Signature

```lua
*GetItemGlyphMinLevels(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID containing the glyph. |
| slotIndex | integer | The slot index of the glyph. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| minLevel | integer:nilable | The minimum level required to use the glyph, or nil if not applicable. |
| minChampionPoints | integer:nilable | The minimum champion points required to use the glyph, or nil if not applicable. |

## Example

```lua
local bagId = INVENTORY_BACKPACK
local slotIndex = 1
local level, championPoints = GetItemGlyphMinLevels(bagId, slotIndex)

if championPoints then
    -- Calculate total requirement including champion points
    local totalRequirement = 50 + championPoints
end
