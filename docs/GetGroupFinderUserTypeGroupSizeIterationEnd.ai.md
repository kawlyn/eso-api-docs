+++
title = "GetGroupFinderUserTypeGroupSizeIterationEnd"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupFinderUserTypeGroupSizeIterationEnd

Returns the maximum group size for a specific group finder user type.

## Signature

```lua
GetGroupFinderUserTypeGroupSizeIterationEnd(*[GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType]* _userType_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | [GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] | The group finder user type to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| groupSize | [GroupFinderGroupSize|#GroupFinderGroupSize] | The maximum group size for the specified user type. |

## Example

```lua
local maxGroupSize = GetGroupFinderUserTypeGroupSizeIterationEnd(GroupFinderGroupListingUserType.Leader)
