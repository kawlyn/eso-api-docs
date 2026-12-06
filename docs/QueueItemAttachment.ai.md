+++
title = "QueueItemAttachment"
api_version = "101051"
category = "General"
+++

# QueueItemAttachment

Queues an item from a specific bag and slot to a specific attachment slot index for a mail.

## Signature

```lua
QueueItemAttachment(*[Bag|#Bag]* _bagId_, *integer* _slotIndex_, *luaindex* _attachmentSlot_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID containing the item to attach. |
| slotIndex | integer | The slot index within the bag. |
| attachmentSlot | luaindex | The attachment slot index to queue the item to. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| itemAttachmentResult | integer | An integer indicating the result of the attachment attempt. |

## Example

```lua
local bag, index = ZO_Inventory_GetBagAndIndex(inventorySlot)
local result = QueueItemAttachment(bag, index, i)

if result == MAIL_ATTACHMENT_RESULT_ALREADY_ATTACHED then
    ZO_Alert(UI_ALERT_CATEGORY_ERROR, SOUNDS.NEGATIVE_CLICK, GetString(SI_MAIL_ALREADY_ATTACHED))
end
