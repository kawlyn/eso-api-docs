+++
title = "DoesGuildHavePrivilege"
api_version = "101051"
category = "Guilds"
+++

# DoesGuildHavePrivilege

Checks if a specified guild has a specific privilege.

## Signature

```lua
DoesGuildHavePrivilege(*integer* _guildId_, *[GuildPrivilege|#GuildPrivilege]* _privilege_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| privilege | [GuildPrivilege|#GuildPrivilege] | The privilege to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasPrivilege | bool | True if the guild has the privilege, false otherwise. |

## Example

```lua
local guildId = 12345
if DoesGuildHavePrivilege(guildId, GUILD_PRIVILEGE_BANK_DEPOSIT) then
    print("Can deposit to bank")
end
