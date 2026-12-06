+++
title = "GetBattlegroundGameType"
api_version = "101051"
category = "General"
+++

# GetBattlegroundGameType

Returns the game type for a specific battleground.

## Signature

```lua
GetBattlegroundGameType(integer battlegroundId, luaindex:nilable roundIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| battlegroundId | integer | The ID of the battleground. |
| roundIndex | luaindex:nilable | The index of the round. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| gameType | [BattlegroundGameType] | The game type of the battleground. |

## Example

```lua
local gameType = GetBattlegroundGameType(battlegroundId, roundIndex)
