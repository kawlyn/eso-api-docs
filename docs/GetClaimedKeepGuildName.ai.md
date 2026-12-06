+++
title = "GetClaimedKeepGuildName"
api_version = "101051"
category = "Guilds"
+++

# GetClaimedKeepGuildName

Returns the name of the guild that currently controls the specified keep.

## Signature

```lua
GetClaimedKeepGuildName(*integer* _keepId_, *[BattlegroundQueryContextType|#BattlegroundQueryContextType]* _battlegroundContext_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| keepId | integer | The ID of the keep. |
| battlegroundContext | [BattlegroundQueryContextType|#BattlegroundQueryContextType] | The context type for the query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| guildName | string | The name of the controlling guild, or an empty string if the keep is unclaimed. |

## Example

```lua
local keepId = 12345
local battlegroundContext = BATTLEGROUND_QUERY_CONTEXT_TYPE_DEFAULT
local guildName = GetClaimedKeepGuildName(keepId, battlegroundContext)
if guildName == "" then
    guildName = GetString(SI_KEEP_UNCLAIMED_GUILD)
end
