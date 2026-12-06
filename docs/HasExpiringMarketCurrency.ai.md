+++
title = "HasExpiringMarketCurrency"
api_version = "101051"
category = "General"
+++

# HasExpiringMarketCurrency

Checks if the player has market currency that is about to expire.

## Signature

```lua
HasExpiringMarketCurrency()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasExpiringMarketCurrency | bool | True if market currency is about to expire. |

## Example

```lua
local function IsKeybindVisible()
    if not HasExpiringMarketCurrency() then
        return false
    end
    return true
end
