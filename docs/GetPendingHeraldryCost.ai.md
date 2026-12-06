+++
title = "GetPendingHeraldryCost"
api_version = "101051"
category = "General"
+++

# GetPendingHeraldryCost

Returns the cost required to apply pending changes to a guild's heraldry.

## Signature

```lua
GetPendingHeraldryCost()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| pendingCost | integer | The cost required to apply pending changes to a guild's heraldry. |

## Example

```lua
local pendingCost = GetPendingHeraldryCost()
local heraldryFunds = GetHeraldryGuildBankedMoney()
if heraldryFunds and pendingCost <= heraldryFunds then
    -- Logic to apply changes
end
