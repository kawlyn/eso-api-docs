+++
title = "GetMailAttachmentInfo"
api_version = "101051"
category = "General"
+++

# GetMailAttachmentInfo

Retrieves the number of attachments, the amount of attached money, and the COD amount for a specific mail item.

## Signature

```lua
GetMailAttachmentInfo(id64 mailId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| mailId | id64 | The ID of the mail item. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numAttachments | integer | The number of attachments. |
| attachedMoney | integer | The amount of attached money. |
| codAmount | integer | The amount of COD (Cash on Delivery). |

## Example

```lua
local mailId = 12345
local numAttachments, attachedMoney, codAmount = GetMailAttachmentInfo(mailId)
if numAttachments > 0 or attachedMoney > 0 then
    print("Mail has attachments or money.")
end
