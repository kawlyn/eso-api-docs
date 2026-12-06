+++
title = "DoesGuildHaveRoleAttribute"
api_version = "101051"
category = "Guilds"
+++

# DoesGuildHaveRoleAttribute

Checks if a specified role attribute exists for a given guild.

## Signature

```lua
DoesGuildHaveRoleAttribute(*integer* _guildId_, *[LFGRole|#LFGRole]* _role_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild to check. |
| role | [LFGRole|#LFGRole] | The role attribute to check for. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasRole | bool | True if the guild has the role, false otherwise. |

## Example

```lua
local guildId = 12345
local role = LFGRole.Tank
if DoesGuildHaveRoleAttribute(guildId, role) then
    print("Guild has the role.")
end
