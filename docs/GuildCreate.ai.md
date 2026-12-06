+++
title = "GuildCreate"
api_version = "101051"
category = "Guilds"
+++

# GuildCreate

Creates a new guild with the specified name and alliance.

## Signature

```lua
GuildCreate(string guildName, [Alliance|#Alliance] guildAlliance)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildName | string | The name of the guild to create. |
| guildAlliance | [Alliance|#Alliance] | The alliance the guild belongs to. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
GuildCreate("MyGuild", ALLIANCE_ALDMERI_DOMINION)
