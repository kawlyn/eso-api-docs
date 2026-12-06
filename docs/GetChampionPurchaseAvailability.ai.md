+++
title = "GetChampionPurchaseAvailability"
api_version = "101051"
category = "General"
+++

# GetChampionPurchaseAvailability

Checks if a champion purchase is available and returns a result indicating success or failure.

## Signature

```lua
GetChampionPurchaseAvailability()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | ChampionPurchaseResult | Indicates the availability of a champion purchase. |

## Example

```lua
local result = GetChampionPurchaseAvailability()
if result ~= CHAMPION_PURCHASE_SUCCESS then
    ZO_AlertEvent(EVENT_CHAMPION_PURCHASE_RESULT, result)
    return NOT_HANDLED
end
