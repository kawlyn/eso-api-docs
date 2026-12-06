+++
title = "GetInventoryItemPreviewVariationDisplayName"
api_version = "101051"
category = "General"
+++

# GetInventoryItemPreviewVariationDisplayName

Returns the display name of a specific preview variation for an item in the inventory.

## Signature

```lua
GetInventoryItemPreviewVariationDisplayName(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_, *luaindex* _variation_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID containing the item. |
| slotIndex | integer | The slot index of the item. |
| variation | luaindex | The index of the preview variation. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| variationDisplayName | string | The display name of the preview variation. |

## Example

```lua
local name = GetInventoryItemPreviewVariationDisplayName(INVENTORY_BACKPACK, 1, 0)
