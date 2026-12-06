+++
title = "GetQueuedItemAttachmentInfo"
api_version = "101051"
category = "General"
+++

# GetQueuedItemAttachmentInfo

Returns information about the item currently attached to a specific mail attachment slot.

## Signature

```lua
GetQueuedItemAttachmentInfo(*luaindex* _attachmentSlot_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| attachmentSlot | luaindex | The index of the attachment slot. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| bagId | [Bag|#Bag] | The bag ID of the queued item. |
| slotIndex | integer | The slot index of the queued item. |
| icon | textureName | The icon of the queued item. |
| stack | integer | The stack size of the queued item. |

## Example

```lua
for i = 1, MAIL_MAX_ATTACHED_ITEMS do
    local queuedBagId, queuedSlotIndex = GetQueuedItemAttachmentInfo(i)
    if queuedBagId == bagId and queuedSlotIndex == slotIndex then
        return i
    end
end
