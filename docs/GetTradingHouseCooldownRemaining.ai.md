+++
title = "GetTradingHouseCooldownRemaining"
api_version = "101051"
category = "General"
+++

# GetTradingHouseCooldownRemaining

Returns the remaining cooldown time in milliseconds for the trading house search feature.

## Signature

```lua
GetTradingHouseCooldownRemaining()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| cooldownMilliseconds | integer | The remaining cooldown time in milliseconds for the trading house search feature. |

## Example

```lua
local remaining = GetTradingHouseCooldownRemaining()
