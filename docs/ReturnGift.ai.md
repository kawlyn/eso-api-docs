+++
title = "ReturnGift"
api_version = "101051"
category = "General"
+++

# ReturnGift

Returns a gift to the sender with an optional note.

## Signature

```lua
ReturnGift(*id64* _giftId_, *string* _note_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| giftId | id64 | The ID of the gift to return. |
| note | string | The note to include with the returned gift. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local giftId = 123456789
local note = "Here is your item back."
ReturnGift(giftId, note)
