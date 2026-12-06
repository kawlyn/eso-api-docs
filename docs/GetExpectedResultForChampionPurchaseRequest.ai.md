+++
title = "GetExpectedResultForChampionPurchaseRequest"
api_version = "101051"
category = "General"
+++

# GetExpectedResultForChampionPurchaseRequest

Returns the result of a pending champion purchase request.

## Signature

```lua
GetExpectedResultForChampionPurchaseRequest()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| result | ChampionPurchaseResult | The result of the pending champion purchase request. |

## Example

```lua
local result = GetExpectedResultForChampionPurchaseRequest()
if result ~= CHAMPION_PURCHASE_SUCCESS then
    ZO_AlertEvent(EVENT_CHAMPION_PURCHASE_RESULT, result)
end
