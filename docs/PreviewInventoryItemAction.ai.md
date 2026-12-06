+++
title = "PreviewInventoryItemAction"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# PreviewInventoryItemAction

Triggers the preview of an item action, such as a weapon style or mount, based on the specified bag, slot, variation, and action indices.

## Signature

```lua
PreviewInventoryItemAction(bagId, slotIndex, variation, action)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID containing the item. |
| slotIndex | integer | The slot index within the bag. |
| variation | luaindex | The variation index of the item. |
| action | luaindex | The action index to preview. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
PreviewInventoryItemAction(INVENTORY_BACKPACK, 1, 0, 0)
