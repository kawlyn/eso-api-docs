+++
title = "PrepareChampionPurchaseRequest"
api_version = "101051"
category = "General"
+++

# PrepareChampionPurchaseRequest

Prepares a request for purchasing champion points, indicating if a respec is required.

## Signature

```lua
PrepareChampionPurchaseRequest(bool _respecNeeded_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| respecNeeded | bool | Indicates whether a respec is required for the purchase. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local respecNeeded = CHAMPION_DATA_MANAGER:IsRespecNeeded()
PrepareChampionPurchaseRequest(respecNeeded)
