+++
title = "SetGroupFinderUserTypeGroupListingEnforceRoles"
api_version = "101051"
category = "Group & Instance"
+++

# SetGroupFinderUserTypeGroupListingEnforceRoles

Sets whether roles are enforced for a specific group finder listing user type.

## Signature

```lua
SetGroupFinderUserTypeGroupListingEnforceRoles([GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] userType, bool enforceRoles)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | [GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] | Sets the user type for the group listing. |
| enforceRoles | bool | Sets whether roles are enforced for the group listing. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetGroupFinderUserTypeGroupListingEnforceRoles(GROUP_FINDER_USER_TYPE_LFG, true)
