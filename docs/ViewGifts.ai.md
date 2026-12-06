+++
title = "ViewGifts"
api_version = "101051"
category = "General"
+++

# ViewGifts

Marks one or more gift items as viewed.

## Signature

```lua
ViewGifts(*id64* _giftIds_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| giftIds | id64 | The gift IDs to mark as viewed. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
ViewGifts(self.giftId)
