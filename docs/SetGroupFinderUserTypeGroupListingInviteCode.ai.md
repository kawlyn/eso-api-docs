+++
title = "SetGroupFinderUserTypeGroupListingInviteCode"
api_version = "101051"
category = "Group & Instance"
+++

# SetGroupFinderUserTypeGroupListingInviteCode

Sets the invite code for a specific group finder listing user type.

## Signature

```lua
SetGroupFinderUserTypeGroupListingInviteCode([GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] userType, integer inviteCode)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | [GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] | The type of user for the group listing. |
| inviteCode | integer | The invite code to set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetGroupFinderUserTypeGroupListingInviteCode(GROUP_FINDER_USER_TYPE_LEADER, 12345)
