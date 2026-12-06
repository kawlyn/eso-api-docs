+++
title = "GetGroupFinderUserTypeGroupListingAttainedRoleCount"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupFinderUserTypeGroupListingAttainedRoleCount

Returns the number of players with a specific role for a given user type in a group finder listing.

## Signature

```lua
GetGroupFinderUserTypeGroupListingAttainedRoleCount([GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] userType, [LFGRole|#LFGRole] role)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | GroupFinderGroupListingUserType | The type of user in the group listing. |
| role | LFGRole | The role to count. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| count | integer | The number of players with the specified role. |

## Example

```lua
local count = GetGroupFinderUserTypeGroupListingAttainedRoleCount(GROUP_FINDER_USER_TYPE_LEADER, LFG_ROLE_TANK)
