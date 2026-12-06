+++
title = "DoesBattlegroundHaveRounds"
api_version = "101051"
category = "General"
+++

# DoesBattlegroundHaveRounds

Checks whether a specific battleground has multiple rounds.

## Signature

```lua
DoesBattlegroundHaveRounds(*integer* _battlegroundId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| battlegroundId | integer | The unique identifier of the battleground. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasRounds | bool | `true` if the battleground has multiple rounds, otherwise `false`. |

## Example

```lua
local hasRounds = DoesBattlegroundHaveRounds(self.currentBattlegroundId)
