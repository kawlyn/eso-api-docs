+++
title = "ShouldDisplaySelfKickedFromGuildAlert"
api_version = "101051"
category = "Guilds"
+++

# ShouldDisplaySelfKickedFromGuildAlert

Determines whether to display a self-kicked from guild alert based on the provided guild ID.

## Signature

```lua
ShouldDisplaySelfKickedFromGuildAlert(*integer* _guildId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild the player left. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| shouldDisplay | bool | True if the alert should be displayed, false otherwise. |

## Example

```lua
if ShouldDisplaySelfKickedFromGuildAlert(guildId) then
    -- Logic to show alert
end
