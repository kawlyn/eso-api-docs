+++
title = "SetGroupFinderUserTypeGroupListingTitle"
api_version = "101051"
category = "Group & Instance"
+++

# SetGroupFinderUserTypeGroupListingTitle

Sets the title for a specific group finder listing user type.

## Signature

```lua
SetGroupFinderUserTypeGroupListingTitle([GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] userType, string name)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | [GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] | The user type for the group listing. |
| name | string | The title string to set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetGroupFinderUserTypeGroupListingTitle(GROUP_FINDER_USER_TYPE_DPS, "DPS Group")
