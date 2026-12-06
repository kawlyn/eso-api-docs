+++
title = "GetGroupFinderUserTypeGroupSizeIterationBegin"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupFinderUserTypeGroupSizeIterationBegin

Returns the minimum group size for a specific user type in the group finder.

## Signature

```lua
GetGroupFinderUserTypeGroupSizeIterationBegin([GroupFinderGroupListingUserType] userType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | [GroupFinderGroupListingUserType] | The user type for the group listing. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| groupSize | [GroupFinderGroupSize] | The minimum group size for the specified user type. |

## Example

```lua
local userType = GROUP_FINDER_USER_TYPE_DPS
local groupSize = GetGroupFinderUserTypeGroupSizeIterationBegin(userType)
