+++
title = "GetQueuedMoneyAttachment"
api_version = "101051"
category = "General"
+++

# GetQueuedMoneyAttachment

Retrieves the amount of gold queued for attachment to a mail.

## Signature

```lua
GetQueuedMoneyAttachment()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| amount | integer | The amount of gold queued for attachment. |

## Example

```lua
local goldAmount = GetQueuedMoneyAttachment()
ZO_DefaultCurrencyInputField_SetCurrencyAmount(self.sendCurrency, goldAmount)
