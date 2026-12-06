+++
title = "IsPlayerGuildMaster"
api_version = "101051"
category = "Guilds"
+++

# IsPlayerGuildMaster

Checks if the player is the master of the specified guild.

## Signature

```lua
IsPlayerGuildMaster(*integer* _guildId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isGuildMaster | bool | True if the player is the master, false otherwise. |

## Example

```lua
if IsPlayerGuildMaster(guildId) then
    -- Logic for when the player is the guild master
end
