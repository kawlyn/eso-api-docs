+++
title = "BuyBankSpace"
api_version = "101051"
category = "General"
+++

# BuyBankSpace

Purchases additional bank space when triggered by a dialog callback.

## Signature

```lua
BuyBankSpace()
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
BuyBankSpace()
ZO_AlertNoSuppression(UI_ALERT_CATEGORY_ALERT, nil, GetString(SI_GAMEPAD_BANK_UPGRADED_ALERT))
