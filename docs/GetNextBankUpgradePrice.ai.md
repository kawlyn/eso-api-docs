+++
title = "GetNextBankUpgradePrice"
api_version = "101051"
category = "General"
+++

# GetNextBankUpgradePrice

Returns the cost required to upgrade the bank to the next tier.

## Signature

```lua
GetNextBankUpgradePrice()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| cost | integer | The cost required to upgrade the bank to the next tier. |

## Example

```lua
local cost = GetNextBankUpgradePrice()
if GetCurrencyAmount(CURT_MONEY, CURRENCY_LOCATION_CHARACTER) >= cost then
    return zo_strformat(SI_BANK_UPGRADE_TEXT, ZO_Currency_FormatGamepad(CURT_MONEY, cost, ZO_CURRENCY_FORMAT_AMOUNT_ICON))
end
