+++
title = "IsGiftRecipientNameValid"
api_version = "101051"
category = "General"
+++

# IsGiftRecipientNameValid

Checks if a recipient name is valid for gifting.

## Signature

```lua
IsGiftRecipientNameValid(*string* _recipientName_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| recipientName | string | The name of the potential gift recipient. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | GiftBoxActionResult | A result indicating whether the recipient name is valid. |

## Example

```lua
local recipientDisplayName = nameEditControl:GetText()
local result, errorText = IsGiftRecipientNameValid(recipientDisplayName)
if result ~= GIFT_ACTION_RESULT_SUCCESS then
    -- Handle invalid name
end
