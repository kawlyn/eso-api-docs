+++
title = "DoesBattlegroundHaveLimitedPlayerLives"
api_version = "101051"
category = "General"
+++

# DoesBattlegroundHaveLimitedPlayerLives

Checks whether a specific battleground allows a limited number of lives for players.

## Signature

```lua
DoesBattlegroundHaveLimitedPlayerLives(*integer* _battlegroundId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| battlegroundId | integer | The ID of the battleground to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasLimitedLives | bool | True if the battleground has a limited number of lives, false otherwise. |

## Example

```lua
local hasLimitedLives = DoesBattlegroundHaveLimitedPlayerLives(self.currentBattlegroundId)
self.livesHeaderControl:SetHidden(not hasLimitedLives)
