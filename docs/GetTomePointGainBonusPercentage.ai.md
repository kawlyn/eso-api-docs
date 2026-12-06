+++
title = "GetTomePointGainBonusPercentage"
api_version = "101051"
category = "General"
+++

# GetTomePointGainBonusPercentage

Returns the percentage bonus for gaining Tome points.

## Signature

```lua
GetTomePointGainBonusPercentage()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| bonusPercentage | integer | The percentage bonus for gaining Tome points. |

## Example

```lua
local currencyBonusPercentage = GetTomePointGainBonusPercentage()
local hasCurrencyBonus = currencyBonusPercentage > 0
self.currencyBonusContainer:SetHidden(not hasCurrencyBonus)
