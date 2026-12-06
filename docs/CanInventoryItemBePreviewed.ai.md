+++
title = "CanInventoryItemBePreviewed"
api_version = "101051"
category = "General"
+++

# CanInventoryItemBePreviewed

Checks if an item in the specified inventory slot can be previewed in the character preview pane.

## Signature

```lua
CanInventoryItemBePreviewed(bagId, slotIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag identifier. |
| slotIndex | integer | The slot index. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canPreview | bool | True if the item can be previewed, false otherwise. |

## Example

```lua
local canPreview = CanInventoryItemBePreviewed(bagId, slotIndex)
if canPreview then
    -- Proceed with previewing the item
end
