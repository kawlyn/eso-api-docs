+++
title = "PreviewInventoryItem"
api_version = "101051"
category = "General"
+++

# PreviewInventoryItem

Displays a preview of an item from the inventory based on the specified bag, slot, and variation.

## Signature

```lua
PreviewInventoryItem(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_, *luaindex* _variation_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag containing the item to preview. |
| slotIndex | integer | The slot index within the bag. |
| variation | luaindex | The variation index of the item. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
-- Example usage from ZO_ItemPreviewType_InventoryItem:Apply
PreviewInventoryItem(self.bag, self.slot, variationIndex)
