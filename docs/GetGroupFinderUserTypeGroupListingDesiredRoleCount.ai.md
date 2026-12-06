+++
title = "GetGroupFinderUserTypeGroupListingDesiredRoleCount"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupFinderUserTypeGroupListingDesiredRoleCount

Returns the number of players with a specific desired role for a given user type in the group finder listing.

## Signature

```lua
GetGroupFinderUserTypeGroupListingDesiredRoleCount([GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] userType, [LFGRole|#LFGRole] role)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | GroupFinderGroupListingUserType | None |
| role | LFGRole | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| count | integer | None |

## Example

```lua
local count = GetGroupFinderUserTypeGroupListingDesiredRoleCount(GROUP_FINDER_USER_TYPE, LFG_ROLE_DPS)
