+++
title = "DoesGuildHistoryEventCategoryHaveUpToDateEvents"
api_version = "101051"
category = "Guilds"
+++

# DoesGuildHistoryEventCategoryHaveUpToDateEvents

Checks if a specific guild history event category has events that are up to date.

## Signature

```lua
DoesGuildHistoryEventCategoryHaveUpToDateEvents(*integer* _guildId_, *[GuildHistoryEventCategory|#GuildHistoryEventCategory]* _category_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | None |
| category | [GuildHistoryEventCategory|#GuildHistoryEventCategory] | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasUpToDateEvents | bool | None |

## Example

```lua
local hasUpToDateEvents = DoesGuildHistoryEventCategoryHaveUpToDateEvents(guildId, category)
