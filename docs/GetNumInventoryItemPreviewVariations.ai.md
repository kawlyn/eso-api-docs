+++
title = "GetNumInventoryItemPreviewVariations"
api_version = "101051"
category = "General"
+++

# GetNumInventoryItemPreviewVariations

Returns the number of preview variations for an item in the inventory at the specified bag and slot.

## Signature

```lua
GetNumInventoryItemPreviewVariations(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | Bag ID. |
| slotIndex | integer | Slot index. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numVariations | integer | Number of variations. |

## Example

```lua
local numVariations = GetNumInventoryItemPreviewVariations(self.bag, self.slot)
