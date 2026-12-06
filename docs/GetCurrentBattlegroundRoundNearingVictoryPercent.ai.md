+++
title = "GetCurrentBattlegroundRoundNearingVictoryPercent"
api_version = "101051"
category = "General"
+++

# GetCurrentBattlegroundRoundNearingVictoryPercent

Returns the percentage threshold at which a battleground round is considered nearing victory.

## Signature

```lua
GetCurrentBattlegroundRoundNearingVictoryPercent(*luaindex:nilable* _roundIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| roundIndex | luaindex:nilable | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| nearingVictoryPercent | number | The percentage threshold for a battleground round nearing victory. |

## Example

```lua
local nearingVictoryPercent = GetCurrentBattlegroundRoundNearingVictoryPercent()
