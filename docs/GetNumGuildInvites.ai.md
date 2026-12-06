+++
title = "GetNumGuildInvites"
api_version = "101051"
category = "Guilds"
+++

# GetNumGuildInvites

Returns the number of pending guild invites.

## Signature

```lua
GetNumGuildInvites()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numGuildInvites | integer | The number of pending guild invites. |

## Example

```lua
for i = 1, GetNumGuildInvites() do
    local guildId, guildName, guildAlliance, inviterDisplayName, note = GetGuildInviteInfo(i)
end
