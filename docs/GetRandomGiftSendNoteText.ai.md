+++
title = "GetRandomGiftSendNoteText"
api_version = "101051"
category = "General"
+++

# GetRandomGiftSendNoteText

Returns a random note text string used for gift messages.

## Signature

```lua
GetRandomGiftSendNoteText()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| giftSendNoteText | string | A random note text string used for gift messages. |

## Example

```lua
local noteText = GetRandomGiftSendNoteText()
noteEditBox:SetText(noteText)
