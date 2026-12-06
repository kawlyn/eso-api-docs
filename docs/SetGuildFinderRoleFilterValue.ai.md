+++
title = "SetGuildFinderRoleFilterValue"
api_version = "101051"
category = "Guilds"
+++

# SetGuildFinderRoleFilterValue

Sets the filter value for a specific role in the guild finder.

## Signature

```lua
SetGuildFinderRoleFilterValue([LFGRole|#LFGRole] role, bool hasRole)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| role | [LFGRole|#LFGRole] | The role to set the filter value for. |
| hasRole | bool | Whether the role is currently selected or active. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetGuildFinderRoleFilterValue(LFGRole_Tank, true)
