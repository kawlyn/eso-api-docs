+++
title = "GetQueuedCOD"
api_version = "101051"
category = "General"
+++

# GetQueuedCOD

Returns the amount of gold queued for a Cash on Delivery (COD) mail attachment.

## Signature

```lua
GetQueuedCOD()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| amount | integer | The amount of gold queued for a Cash on Delivery (COD) mail attachment. |

## Example

```lua
local currentCOD = GetQueuedCOD()
ZO_DefaultCurrencyInputField_SetCurrencyAmount(self.sendCurrency, currentCOD)
