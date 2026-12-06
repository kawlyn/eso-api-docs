+++
title = "IsPlayerInGuild"
api_version = "101051"
category = "Guilds"
+++

# IsPlayerInGuild

Checks if the player is a member of a specific guild.

## Signature

```lua
IsPlayerInGuild(*integer* _guildId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isInGuild | bool | `true` if the player is a member of the specified guild, `false` otherwise. |

## Example

```lua
local guildId = 1
if IsPlayerInGuild(guildId) then
    print("You are in the guild.")
else
    print("You are not in the guild.")
end
