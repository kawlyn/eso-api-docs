+++
title = "GetGroupMemberSelectedRole"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupMemberSelectedRole

Returns the selected role (DPS, Tank, Healer, or Invalid) for a specific group member unit tag.

## Signature

```lua
GetGroupMemberSelectedRole(string unitTag)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| unitTag | string | The unit tag of the group member. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| role | [LFGRole] | The selected role of the group member. |

## Example

```lua
local selectedRole = GetGroupMemberSelectedRole("player")
if selectedRole == LFG_ROLE_TANK then
    -- Handle tank logic
end
