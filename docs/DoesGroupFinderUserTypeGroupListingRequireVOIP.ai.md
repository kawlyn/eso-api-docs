+++
title = "DoesGroupFinderUserTypeGroupListingRequireVOIP"
api_version = "101051"
category = "Group & Instance"
+++

# DoesGroupFinderUserTypeGroupListingRequireVOIP

Checks whether a specific group listing user type requires VOIP.

## Signature

```lua
DoesGroupFinderUserTypeGroupListingRequireVOIP([GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] userType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | [GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] | The type of user to check for VOIP requirements. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| setState | bool | True if the group listing requires VOIP, false otherwise. |

## Example

```lua
local requiresVOIP = DoesGroupFinderUserTypeGroupListingRequireVOIP(GroupFinderGroupListingUserType.Group)
