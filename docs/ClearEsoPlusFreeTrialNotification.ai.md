+++
title = "ClearEsoPlusFreeTrialNotification"
api_version = "101051"
category = "General"
+++

# ClearEsoPlusFreeTrialNotification

Clears the ESO Plus free trial notification.

## Signature

```lua
ClearEsoPlusFreeTrialNotification()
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
ZO_EsoPlusSubscriptionStatusProvider:Accept()
ShowEsoPlusPage(MARKET_OPEN_OPERATION_NOTIFICATION)
ClearEsoPlusFreeTrialNotification()
