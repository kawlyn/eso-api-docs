+++
title = "DoesGroupFinderUserTypeGroupListingRequireInviteCode"
api_version = "101051"
category = "Group & Instance"
+++

# DoesGroupFinderUserTypeGroupListingRequireInviteCode

Checks whether a specific group finder listing type requires an invite code.

## Signature

```lua
DoesGroupFinderUserTypeGroupListingRequireInviteCode([GroupFinderGroupListingUserType] userType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | [GroupFinderGroupListingUserType] | The type of user for the group listing. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| requiresInviteCode | bool | True if an invite code is required, false otherwise. |

## Example

```lua
local requiresInviteCode = DoesGroupFinderUserTypeGroupListingRequireInviteCode(GroupFinderGroupListingUserType.Leader)
