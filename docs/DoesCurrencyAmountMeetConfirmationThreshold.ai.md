+++
title = "DoesCurrencyAmountMeetConfirmationThreshold"
api_version = "101051"
category = "General"
+++

# DoesCurrencyAmountMeetConfirmationThreshold

Checks if the specified currency amount meets the game's confirmation threshold for trading or selling.

## Signature

```lua
DoesCurrencyAmountMeetConfirmationThreshold([CurrencyType|#CurrencyType] currencyType, integer currencyQuantity)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| currencyType | [CurrencyType|#CurrencyType] | The type of currency to evaluate. |
| currencyQuantity | integer | The amount of the currency to evaluate. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| showConfirmation | bool | True if the amount meets the confirmation threshold, false otherwise. |

## Example

```lua
local costGold = 50000
local confirmGold = DoesCurrencyAmountMeetConfirmationThreshold(CURT_MONEY, costGold)
if confirmGold then
    print("Confirmation required for gold transaction.")
end
