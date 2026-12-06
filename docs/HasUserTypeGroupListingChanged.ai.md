+++
title = "HasUserTypeGroupListingChanged"
api_version = "101051"
category = "Group & Instance"
+++

# HasUserTypeGroupListingChanged

Checks if the group listing for a specific user type has changed.

## Signature

```lua
HasUserTypeGroupListingChanged([GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] userType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | GroupFinderGroupListingUserType | The user type to check for listing changes. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasChanged | bool | True if the listing for the specified user type has changed, false otherwise. |

## Example

```lua
local hasChanged = HasUserTypeGroupListingChanged(GROUP_FINDER_USER_TYPE_LEADER)
