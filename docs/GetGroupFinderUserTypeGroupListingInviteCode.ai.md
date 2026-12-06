+++
title = "GetGroupFinderUserTypeGroupListingInviteCode"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupFinderUserTypeGroupListingInviteCode

Retrieves the invite code for a specific group finder user type.

## Signature

```lua
GetGroupFinderUserTypeGroupListingInviteCode([GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] userType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | GroupFinderGroupListingUserType | The user type to query for the invite code. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| inviteCode | integer | The invite code for the specified user type. |

## Example

```lua
local inviteCode = GetGroupFinderUserTypeGroupListingInviteCode(GROUP_FINDER_USER_TYPE_LEADER)
