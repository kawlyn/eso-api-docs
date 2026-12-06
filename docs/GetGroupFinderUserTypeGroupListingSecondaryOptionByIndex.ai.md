+++
title = "GetGroupFinderUserTypeGroupListingSecondaryOptionByIndex"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupFinderUserTypeGroupListingSecondaryOptionByIndex

Returns the name and state set of the secondary option for a specific user type at a given index.

## Signature

```lua
GetGroupFinderUserTypeGroupListingSecondaryOptionByIndex(userType, index)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | GroupFinderGroupListingUserType | The type of user. |
| index | luaindex | The index of the secondary option. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the secondary option. |
| setState | bool | The state set for the secondary option. |

## Example

```lua
local userType = GROUP_FINDER_USER_TYPE_LOOKING_FOR_GROUP
local index = 1
local name, setState = GetGroupFinderUserTypeGroupListingSecondaryOptionByIndex(userType, index)
