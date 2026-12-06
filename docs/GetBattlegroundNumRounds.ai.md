+++
title = "GetBattlegroundNumRounds"
api_version = "101051"
category = "General"
+++

# GetBattlegroundNumRounds

Returns the total number of rounds for a specific battleground.

## Signature

```lua
GetBattlegroundNumRounds(integer battlegroundId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| battlegroundId | integer | The ID of the battleground. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numRounds | integer | The total number of rounds in the battleground. |

## Example

```lua
local maxRounds = zo_floor(GetBattlegroundNumRounds(GetCurrentBattlegroundId()) / 2 + 1)
