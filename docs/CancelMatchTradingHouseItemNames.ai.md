+++
title = "CancelMatchTradingHouseItemNames"
api_version = "101051"
category = "General"
+++

# CancelMatchTradingHouseItemNames

Cancels a pending match search for trading house item names.

## Signature

```lua
CancelMatchTradingHouseItemNames(*integer* _taskId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| taskId | integer | The ID of the pending item name match task to cancel. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
CancelMatchTradingHouseItemNames(12345)
