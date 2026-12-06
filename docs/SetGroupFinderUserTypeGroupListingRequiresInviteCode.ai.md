+++
title = "SetGroupFinderUserTypeGroupListingRequiresInviteCode"
api_version = "101051"
category = "Group & Instance"
+++

# SetGroupFinderUserTypeGroupListingRequiresInviteCode

Sets whether a specific group finder user type listing requires an invite code.

## Signature

```lua
SetGroupFinderUserTypeGroupListingRequiresInviteCode([GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] userType, bool requiresInviteCode)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | [GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] | The type of user listing to update. |
| requiresInviteCode | bool | Whether the listing requires an invite code. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetGroupFinderUserTypeGroupListingRequiresInviteCode(GROUP_FINDER_USER_TYPE_LEADER, true)
