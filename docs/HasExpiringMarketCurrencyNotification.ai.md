+++
title = "HasExpiringMarketCurrencyNotification"
api_version = "101051"
category = "General"
+++

# HasExpiringMarketCurrencyNotification

Checks if the player has an expiring market currency notification pending.

## Signature

```lua
HasExpiringMarketCurrencyNotification()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasNotification | bool | True if an expiring market currency notification exists, otherwise false. |

## Example

```lua
if HasExpiringMarketCurrencyNotification() then
    -- Add notification to list
end
