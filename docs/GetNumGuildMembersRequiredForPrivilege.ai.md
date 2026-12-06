+++
title = "GetNumGuildMembersRequiredForPrivilege"
api_version = "101051"
category = "Guilds"
+++

# GetNumGuildMembersRequiredForPrivilege

Returns the minimum number of guild members required to grant the specified privilege.

## Signature

```lua
GetNumGuildMembersRequiredForPrivilege(*[GuildPrivilege|#GuildPrivilege]* _privilege_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| privilege | GuildPrivilege | The privilege to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numGuildMembers | integer | The minimum number of members required. |

## Example

```lua
local requiredMembers = GetNumGuildMembersRequiredForPrivilege(GUILD_PRIVILEGE_BANK_DEPOSIT)
