+++
title = "PurchaseAttributes"
api_version = "101051"
category = "General"
+++

# PurchaseAttributes

Purchases attribute points for health, magicka, and stamina.

## Signature

```lua
PurchaseAttributes(*integer* _health_, *integer* _magicka_, *integer* _stamina_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| health | integer | The number of health points to purchase. |
| magicka | integer | The number of magicka points to purchase. |
| stamina | integer | The number of stamina points to purchase. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local pendingHealth = 1
local pendingMagicka = 0
local pendingStamina = 1
PurchaseAttributes(pendingHealth, pendingMagicka, pendingStamina)
