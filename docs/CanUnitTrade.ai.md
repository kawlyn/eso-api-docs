+++
title = "CanUnitTrade"
api_version = "101051"
category = "General"
+++

# CanUnitTrade

Checks whether a specific unit is allowed to trade.

## Signature

```lua
CanUnitTrade(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag to check for trade eligibility. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canTrade | bool | True if the unit can trade, false otherwise. |

## Example

```lua
local canTrade = CanUnitTrade("player")
if canTrade then
    -- Logic to proceed with trade
end
