+++
title = "GetGuildRecruitmentRoleValue"
api_version = "101051"
category = "Guilds"
+++

# GetGuildRecruitmentRoleValue

Retrieves whether a specific role is selected for a guild based on recruitment settings.

## Signature

```lua
GetGuildRecruitmentRoleValue(*integer* _guildId_, *[LFGRole|#LFGRole]* _role_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| role | [LFGRole|#LFGRole] | The role to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| selected | bool | True if the role is selected, false otherwise. |

## Example

```lua
local isSelected = GetGuildRecruitmentRoleValue(guildId, LFGRole.Tank)
