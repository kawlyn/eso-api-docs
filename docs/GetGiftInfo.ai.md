+++
title = "GetGiftInfo"
api_version = "101051"
category = "General"
+++

# GetGiftInfo

Returns detailed information about a gift, including its state, sender, recipient, and expiration time.

## Signature

```lua
GetGiftInfo(id64 giftId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| giftId | id64 | The ID of the gift to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| state | ClientGiftState | The state of the gift. |
| seen | bool | Whether the gift has been seen. |
| marketProductId | integer | The ID of the associated market product. |
| senderDisplayName | string | The name of the sender. |
| recipientDisplayName | string | The name of the recipient. |
| expirationTimestampS | integer | The expiration time of the gift. |
| note | string | A note attached to the gift. |
| quantity | integer | The quantity of the gift. |

## Example

```lua
local state, seen, marketProductId, senderName, recipientName, expirationTimeStampS, note, quantity = GetGiftInfo(giftId)
