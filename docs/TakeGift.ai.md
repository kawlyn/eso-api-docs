+++
title = "TakeGift"
api_version = "101051"
category = "General"
+++

# TakeGift

Processes the receipt of a gift by accepting it with an associated note.

## Signature

```lua
TakeGift(*id64* _giftId_, *string* _note_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| giftId | id64 | The ID of the gift to take. |
| note | string | The note text to associate with the gift. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local giftId = 123456789
local note = "Happy Birthday!"
TakeGift(giftId, note)
