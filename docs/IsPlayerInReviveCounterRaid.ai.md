+++
title = "IsPlayerInReviveCounterRaid"
api_version = "101051"
category = "General"
+++

# IsPlayerInReviveCounterRaid

Checks if the player is in a raid where revive costs are tracked or if the raid life display is applicable.

## Signature

```lua
IsPlayerInReviveCounterRaid()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isInReviveCounterRaid | bool | None |

## Example

```lua
local applicable = IsPlayerInReviveCounterRaid() and (IsRaidInProgress() or HasRaidEnded())
