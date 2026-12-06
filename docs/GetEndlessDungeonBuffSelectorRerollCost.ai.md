+++
title = "GetEndlessDungeonBuffSelectorRerollCost"
api_version = "101051"
category = "General"
+++

# GetEndlessDungeonBuffSelectorRerollCost

Returns the cost in currency required to reroll the current buff selector options in the Endless Dungeon.

## Signature

```lua
GetEndlessDungeonBuffSelectorRerollCost()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| rerollCost | integer | The cost in currency to reroll the current buff selector options. |

## Example

```lua
local rerollCost = GetEndlessDungeonBuffSelectorRerollCost()
local currencyAmount = GetCurrencyAmount(CURT_ARCHIVAL_FORTUNES, GetCurrencyPlayerStoredLocation(CURT_ARCHIVAL_FORTUNES))
local canAffordReroll = rerollCost <= currencyAmount
