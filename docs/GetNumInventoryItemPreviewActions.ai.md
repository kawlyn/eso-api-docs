+++
title = "GetNumInventoryItemPreviewActions"
api_version = "101051"
category = "Action Bar & Quickslots"
+++

# GetNumInventoryItemPreviewActions

Returns the number of actions available for a specific inventory item variation.

## Signature

```lua
GetNumInventoryItemPreviewActions(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_, *luaindex* _variation_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | Bag ID. |
| slotIndex | integer | Slot index. |
| variation | luaindex | Variation index. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numActions | integer | Number of actions. |

## Example

```lua
function ZO_ItemPreviewType_InventoryItem:GetNumActions(variationIndex)
    return GetNumInventoryItemPreviewActions(self.bag, self.slot, variationIndex)
end
