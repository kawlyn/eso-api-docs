+++
title = "GetStoreUsedCurrencyTypes"
api_version = "101051"
category = "General"
+++

# GetStoreUsedCurrencyTypes

Returns a table of currency types used in the store.

## Signature

```lua
GetStoreUsedCurrencyTypes()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| currencyType | [CurrencyType|#CurrencyType] | Returns a table of currency types used in the store. |

## Example

```lua
self.storeUsedCurrencies = { GetStoreUsedCurrencyTypes() }
