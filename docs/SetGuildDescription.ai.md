+++
title = "SetGuildDescription"
api_version = "101051"
category = "Guilds"
+++

# SetGuildDescription

Updates the description text for a specific guild.

## Signature

```lua
SetGuildDescription(*integer* _guildId_, *string* _description_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild to update. |
| description | string | The new description text. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local guildId = 12345
local newDescription = "This is the new guild description."
SetGuildDescription(guildId, newDescription)
