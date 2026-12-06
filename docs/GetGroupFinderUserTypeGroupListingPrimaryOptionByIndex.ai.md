+++
title = "GetGroupFinderUserTypeGroupListingPrimaryOptionByIndex"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupFinderUserTypeGroupListingPrimaryOptionByIndex

Retrieves the name and selection state of a primary option for a specific group finder user type at a given index.

## Signature

```lua
GetGroupFinderUserTypeGroupListingPrimaryOptionByIndex(*[GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType]* _userType_, *luaindex* _index_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | [GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] | The user type for the group listing. |
| index | luaindex | The index of the primary option to retrieve. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the primary option. |
| setState | bool | The selection state of the primary option. |

## Example

```lua
local userType = GROUP_FINDER_USER_TYPE_DPS
local index = 1
local name, setState = GetGroupFinderUserTypeGroupListingPrimaryOptionByIndex(userType, index)
