+++
title = "GetRaidBonusMultiplier"
api_version = "101051"
category = "General"
+++

# GetRaidBonusMultiplier

Returns the multiplier used to calculate the raid life score.

## Signature

```lua
GetRaidBonusMultiplier()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| currentLifeScoreBonus | integer | The multiplier value applied to the remaining raid revive counters to determine the score. |

## Example

```lua
local multiplier = GetRaidBonusMultiplier()
