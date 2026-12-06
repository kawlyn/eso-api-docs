+++
title = "RequestResendGift"
api_version = "101051"
category = "General"
+++

# RequestResendGift

Requests the server to resend a gift that was previously returned to the sender.

## Signature

```lua
RequestResendGift(*id64* _giftId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| giftId | id64 | The unique identifier of the gift to resend. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
RequestResendGift(giftId)
