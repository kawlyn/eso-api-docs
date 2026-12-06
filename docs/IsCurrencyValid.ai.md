+++
title = "IsCurrencyValid"
api_version = "101051"
category = "General"
+++

# IsCurrencyValid

Checks if a specified currency type is valid and returns true if it is, otherwise returns false.

## Signature

```lua
IsCurrencyValid(*[CurrencyType|#CurrencyType]* _currencyType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| currencyType | [CurrencyType|#CurrencyType] | The currency type to check for validity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isValidCurrency | bool | True if the currency type is valid, false otherwise. |

## Example

```lua
for currencyType = CURT_ITERATION_BEGIN, CURT_ITERATION_END do
    if IsCurrencyValid(currencyType) then
        -- Process valid currency
    end
end
