+++
title = "GetNextValidGuildMailIdForGuild"
api_version = "101051"
category = "Guilds"
+++

# GetNextValidGuildMailIdForGuild

Returns the next valid mail ID for a specific guild, starting from a given mail ID.

## Signature

```lua
GetNextValidGuildMailIdForGuild(*integer* _guildId_, *id64:nilable* _lastGuildMailId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild to query. |
| lastGuildMailId | id64:nilable | The previous mail ID to find the next one after. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| nextGuildMailId | id64:nilable | The next valid mail ID for the specified guild. |

## Example

```lua
local function GetValidMailIter(guildId)
    return function(_, previousMailId)
        return GetNextValidGuildMailIdForGuild(guildId, previousMailId)
    end
end
