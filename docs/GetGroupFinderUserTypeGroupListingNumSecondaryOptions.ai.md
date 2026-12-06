+++
title = "GetGroupFinderUserTypeGroupListingNumSecondaryOptions"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupFinderUserTypeGroupListingNumSecondaryOptions

Returns the number of secondary options available for a specific group finder user type.

## Signature

```lua
GetGroupFinderUserTypeGroupListingNumSecondaryOptions(userType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | GroupFinderGroupListingUserType | The type of user to query for secondary options. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numOptions | integer | The number of secondary options available for the specified user type. |

## Example

```lua
local userType = GROUP_FINDER_USER_TYPE_DPS
local numOptions = GetGroupFinderUserTypeGroupListingNumSecondaryOptions(userType)
