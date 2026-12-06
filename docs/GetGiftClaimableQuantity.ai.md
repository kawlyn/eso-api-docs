+++
title = "GetGiftClaimableQuantity"
api_version = "101051"
category = "General"
+++

# GetGiftClaimableQuantity

Returns the number of times a gift can be claimed.

## Signature

```lua
GetGiftClaimableQuantity(*id64* _giftId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| giftId | id64 | The ID of the gift. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| quantity | integer | The number of times the gift can be claimed. |

## Example

```lua
local claimableQuantity = GetGiftClaimableQuantity(giftId)
