+++
title = "GetLastCraftingResultCurrencyInfo"
api_version = "101051"
category = "General"
+++

# GetLastCraftingResultCurrencyInfo

Returns information about a specific currency from the last crafting result.

## Signature

```lua
GetLastCraftingResultCurrencyInfo(luaindex resultIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| resultIndex | luaindex | The index of the currency to retrieve information for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| currencyType | [CurrencyType|#CurrencyType] | The type of the currency. |
| currencyAmount | integer | The amount of the currency. |

## Example

```lua
for currencyIndex = 1, numResultCurrencies do
    local currencyType, currencyAmount = GetLastCraftingResultCurrencyInfo(currencyIndex)
end
