+++
title = "GetGuildHistoryEventCategoryAndIndex"
api_version = "101051"
category = "Guilds"
+++

# GetGuildHistoryEventCategoryAndIndex

Returns the category and index of a specific event in a guild's history.

## Signature

```lua
GetGuildHistoryEventCategoryAndIndex(*integer* _guildId_, *integer53* _eventId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| eventId | integer53 | The ID of the event. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| category | [GuildHistoryEventCategory|#GuildHistoryEventCategory]:nilable | The category of the event. |
| eventIndex | luaindex:nilable | The index of the event. |

## Example

No examples found in call sites.
