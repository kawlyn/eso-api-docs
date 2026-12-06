+++
title = "GetPlayerStoredCurrencyAmount"
api_version = "101051"
category = "General"
+++

# GetPlayerStoredCurrencyAmount

Returns the current amount of the specified player stored currency.

## Signature

```lua
GetPlayerStoredCurrencyAmount(*[CurrencyType|#CurrencyType]* _currencyType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| currencyType | CurrencyType | The type of currency to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| amount | integer | The current amount of the specified currency. |

## Example

```lua
local numTokens = GetPlayerStoredCurrencyAmount(CURT_TOME_TOKENS)
if numTokens > 0 then
    print("Tokens available")
end
