+++
title = "IsGroupFinderRoleChangeRequested"
api_version = "101051"
category = "Group & Instance"
+++

# IsGroupFinderRoleChangeRequested

Checks if a role change request is currently active in the Group Finder.

## Signature

```lua
IsGroupFinderRoleChangeRequested()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isRoleChangeRequested | bool | True if a role change request is active, false otherwise. |

## Example

```lua
if IsGroupFinderRoleChangeRequested() then
    return false, GetString(SI_GROUP_FINDER_ROLE_CHANGING)
end
