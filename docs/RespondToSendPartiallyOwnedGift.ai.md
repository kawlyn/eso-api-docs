+++
title = "RespondToSendPartiallyOwnedGift"
api_version = "101051"
category = "General"
+++

# RespondToSendPartiallyOwnedGift

Determines whether to send a partially owned gift based on the provided boolean value.

## Signature

```lua
RespondToSendPartiallyOwnedGift(*bool* _shouldSendGift_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| shouldSendGift | bool | Determines if the partially owned gift should be sent. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
if data.shouldSendPartiallyOwnedGift then
    RespondToSendPartiallyOwnedGift(true)
end
