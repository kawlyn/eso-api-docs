+++
title = "RejectGuildInvite"
api_version = "101051"
category = "Guilds"
+++

# RejectGuildInvite

Rejects a guild invitation for a specific guild ID.

## Signature

```lua
RejectGuildInvite(*integer* _guildId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild to reject the invitation for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
RejectGuildInvite(guildId)
