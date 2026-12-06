+++
title = "RequestExpiringMarketCurrencyInfo"
api_version = "101051"
category = "General"
+++

# RequestExpiringMarketCurrencyInfo

Requests information about expiring market currency from the server.

## Signature

```lua
RequestExpiringMarketCurrencyInfo()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
function OnCrownsUpdated()
    if self:IsShowing() then
        RequestExpiringMarketCurrencyInfo()
    end
end
