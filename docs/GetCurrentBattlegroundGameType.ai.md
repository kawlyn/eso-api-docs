+++
title = "GetCurrentBattlegroundGameType"
api_version = "101051"
category = "General"
+++

# GetCurrentBattlegroundGameType

Returns the current battleground game type for the specified round index.

## Signature

```lua
GetCurrentBattlegroundGameType(luaindex:nilable roundIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| roundIndex | luaindex:nilable |  |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| gameType | [BattlegroundGameType|#BattlegroundGameType] |  |

## Example

```lua
local gameType = GetCurrentBattlegroundGameType()
if gameType == BATTLEGROUND_GAME_TYPE_DEATHMATCH then
    -- Handle deathmatch specific logic
end
