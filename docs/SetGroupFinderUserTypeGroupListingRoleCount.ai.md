+++
title = "SetGroupFinderUserTypeGroupListingRoleCount"
api_version = "101051"
category = "Group & Instance"
+++

# SetGroupFinderUserTypeGroupListingRoleCount

Sets the number of players needed for a specific role in the group finder listing for a given user type.

## Signature

```lua
SetGroupFinderUserTypeGroupListingRoleCount([GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] userType, [LFGRole|#LFGRole] role, integer count)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | [GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] | The user type for the group listing. |
| role | [LFGRole|#LFGRole] | The role to set the count for. |
| count | integer | The number of players needed for the role. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetGroupFinderUserTypeGroupListingRoleCount(GROUP_FINDER_USER_TYPE, LF_ROLE_TANK, 1)
