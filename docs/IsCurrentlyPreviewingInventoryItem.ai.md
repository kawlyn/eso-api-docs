+++
title = "IsCurrentlyPreviewingInventoryItem"
api_version = "101051"
category = "General"
+++

# IsCurrentlyPreviewingInventoryItem

Checks whether an inventory item is currently being previewed in the housing editor.

## Signature

```lua
IsCurrentlyPreviewingInventoryItem(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag identifier. |
| slotIndex | integer | The slot index. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isPreviewing | bool | True if the item is being previewed, false otherwise. |

## Example

```lua
if IsCurrentlyPreviewingInventoryItem(bagId, slotIndex) then
    -- Item is currently being previewed
end
