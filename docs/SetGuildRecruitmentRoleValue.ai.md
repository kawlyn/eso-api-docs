+++
title = "SetGuildRecruitmentRoleValue"
api_version = "101051"
category = "Guilds"
+++

# SetGuildRecruitmentRoleValue

Sets the selected state of a specific role for a guild recruitment listing.

## Signature

```lua
SetGuildRecruitmentRoleValue(integer guildId, [LFGRole|#LFGRole] role, bool selected)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| guildId | integer | The ID of the guild. |
| role | [LFGRole|#LFGRole] | The role to select. |
| selected | bool | Whether the role is selected. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetGuildRecruitmentRoleValue(12345, LFGRole.Tank, true)
