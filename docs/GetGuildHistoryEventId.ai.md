+++
title = "GetGuildHistoryEventId"
api_version = "101051"
category = "Guilds"
+++

# GetGuildHistoryEventId

Retrieves the unique identifier for a specific guild history event based on the guild ID, event category, and event index.

## Signature

```lua
GetGuildHistoryEventId(integer guildId, GuildHistoryEventCategory category, luaindex eventIndex)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| category | [GuildHistoryEventCategory|#GuildHistoryEventCategory] | The category of the event. |
| eventIndex | luaindex | The index of the event. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| eventId | integer53 | The unique identifier of the event. |

## Example

```lua
local eventId = GetGuildHistoryEventId(guildId, category, index)
