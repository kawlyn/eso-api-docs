+++
title = "SetGroupFinderUserTypeGroupListingDescription"
api_version = "101051"
category = "Group & Instance"
+++

# SetGroupFinderUserTypeGroupListingDescription

Sets the description text for a specific group finder listing user type.

## Signature

```lua
SetGroupFinderUserTypeGroupListingDescription([GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] userType, string name)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | [GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] | The user type for the group listing. |
| name | string | The description string to set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetGroupFinderUserTypeGroupListingDescription(GROUP_FINDER_USER_TYPE_DPS, "Main Tank")
