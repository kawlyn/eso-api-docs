+++
title = "IsBankUpgradeAvailable"
api_version = "101051"
category = "General"
+++

# IsBankUpgradeAvailable

Checks if the player can upgrade their bank.

## Signature

```lua
IsBankUpgradeAvailable()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isAvailable | bool | True if the player can upgrade their bank, false otherwise. |

## Example

```lua
return IsBankUpgradeAvailable() and GetBankingBag() == BAG_BANK
