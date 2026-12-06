+++
title = "GetTelvarStonePercentLossOnNonPvpDeath"
api_version = "101051"
category = "General"
+++

# GetTelvarStonePercentLossOnNonPvpDeath

Returns the percentage of Telvar Stones lost upon a non-PvP death.

## Signature

```lua
GetTelvarStonePercentLossOnNonPvpDeath()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| percentLoss | number | The percentage of Telvar Stones lost upon a non-PvP death. |

## Example

```lua
local telvarLossPercentage = zo_floor(GetTelvarStonePercentLossOnNonPvpDeath() * 100)
