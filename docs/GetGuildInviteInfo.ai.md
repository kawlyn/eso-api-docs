+++
title = "GetGuildInviteInfo"
api_version = "101051"
category = "Guilds"
+++

# GetGuildInviteInfo

Retrieves information about a specific guild invite.

## Signature

```lua
GetGuildInviteInfo(index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| index | luaindex | The index of the guild invite to retrieve information for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| guildName | string | The name of the guild. |
| guildAlliance | [Alliance|#Alliance] | The alliance of the guild. |
| inviterDisplayName | string | The display name of the person who sent the invite. |
| note | string | The note associated with the invite. |

## Example

```lua
local guildId, guildName, guildAlliance, inviterDisplayName, note = GetGuildInviteInfo(1)
