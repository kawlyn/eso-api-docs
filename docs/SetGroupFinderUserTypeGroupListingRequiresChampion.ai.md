+++
title = "SetGroupFinderUserTypeGroupListingRequiresChampion"
api_version = "101051"
category = "Group & Instance"
+++

# SetGroupFinderUserTypeGroupListingRequiresChampion

Sets whether a specific group finder user type requires a champion point level.

## Signature

```lua
SetGroupFinderUserTypeGroupListingRequiresChampion(userType, requiresChampion)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | [GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] | The type of user group listing to modify. |
| requiresChampion | bool | True to require champion points, false otherwise. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local userType = GROUP_FINDER_USER_TYPE_DPS
SetGroupFinderUserTypeGroupListingRequiresChampion(userType, true)
