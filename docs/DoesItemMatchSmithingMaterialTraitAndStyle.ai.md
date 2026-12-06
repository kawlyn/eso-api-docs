+++
title = "DoesItemMatchSmithingMaterialTraitAndStyle"
api_version = "101051"
category = "General"
+++

# DoesItemMatchSmithingMaterialTraitAndStyle

Checks if an item in a specific slot matches the specified smithing material ID, trait type, and style ID.

## Signature

```lua
DoesItemMatchSmithingMaterialTraitAndStyle(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_, *integer* _materialItemId_, *[ItemTraitType|#ItemTraitType]* _itemTraitType_, *integer* _itemStyleId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID containing the item. |
| slotIndex | integer | The slot index of the item. |
| materialItemId | integer | The ID of the material to match. |
| itemTraitType | [ItemTraitType|#ItemTraitType] | The trait type to match. |
| itemStyleId | integer | The style ID to match. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isMatchingItem | bool | True if the item matches the material, trait, and style; otherwise, false. |

## Example

```lua
local bagId = INVENTORY_BACKPACK
local slotIndex = 1
local materialId = 12345
local traitType = ITEM_TRAIT_TYPE_IMPROVEMENT
local styleId = 67890

local isMatching = DoesItemMatchSmithingMaterialTraitAndStyle(bagId, slotIndex, materialId, traitType, styleId)
