+++
title = "AddItemToDeconstructMessage"
api_version = "101051"
category = "General"
+++

# AddItemToDeconstructMessage

Adds an item to the deconstruct message queue.

## Signature

```lua
AddItemToDeconstructMessage(bagId, slotIndex, quantity)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID of the item. |
| slotIndex | integer | The slot index of the item. |
| quantity | integer | The quantity of the item to add. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| wasItemAdded | bool | True if the item was added to the message, false otherwise. |

## Example

```lua
PrepareDeconstructMessage()
local bagId, slotIndex = self.extractionSlot:GetItemBagAndSlot(1)
if AddItemToDeconstructMessage(bagId, slotIndex, 1) then
    SendDeconstructMessage()
end
