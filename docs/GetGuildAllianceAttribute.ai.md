+++
title = "GetGuildAllianceAttribute"
api_version = "101051"
category = "Guilds"
+++

# GetGuildAllianceAttribute

Returns the alliance of a guild based on the provided guild ID.

## Signature

```lua
GetGuildAllianceAttribute(*integer* _guildId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| guildAlliance | [Alliance|#Alliance] | The alliance of the guild. |

## Example

```lua
local guildId = 12345
local alliance = GetGuildAllianceAttribute(guildId)
