+++
title = "GetItemTraitCategory"
api_version = "101051"
category = "General"
+++

# GetItemTraitCategory

Returns the trait type category of the item in the specified bag and slot index.

## Signature

```lua
GetItemTraitCategory([Bag|#Bag] bagId, integer slotIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag identifier. |
| slotIndex | integer | The slot index within the bag. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemTraitTypeCategory | [ItemTraitTypeCategory|#ItemTraitTypeCategory] | The trait type category of the item. |

## Example

```lua
local bag, slot = self.retraitSlot:GetBagAndSlot()
local traitCategory = GetItemTraitCategory(bag, slot)
