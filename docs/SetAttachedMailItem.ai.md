+++
title = "SetAttachedMailItem"
api_version = "101051"
category = "General"
+++

# SetAttachedMailItem

Sets the attached mail item on a tooltip for display.

## Signature

```lua
SetAttachedMailItem(*id64* _mailId_, *luaindex* _attachSlot_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| mailId | id64 | The ID of the mail. |
| attachSlot | luaindex | The index of the attachment. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ItemTooltip:SetAttachedMailItem(MAIL_INBOX:GetOpenMailId(), attachmentIndex)
