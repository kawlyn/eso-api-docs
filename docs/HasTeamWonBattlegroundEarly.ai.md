+++
title = "HasTeamWonBattlegroundEarly"
api_version = "101051"
category = "General"
+++

# HasTeamWonBattlegroundEarly

Checks if a team has won a battleground before the standard round completion.

## Signature

```lua
HasTeamWonBattlegroundEarly()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isWonEarly | bool | True if a team has won the battleground early, otherwise false. |

## Example

```lua
local isEarlyWin = HasTeamWonBattlegroundEarly()
