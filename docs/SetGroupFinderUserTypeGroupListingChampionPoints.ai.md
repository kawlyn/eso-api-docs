+++
title = "SetGroupFinderUserTypeGroupListingChampionPoints"
api_version = "101051"
category = "Group & Instance"
+++

# SetGroupFinderUserTypeGroupListingChampionPoints

Sets the champion points for a specific group listing user type.

## Signature

```lua
SetGroupFinderUserTypeGroupListingChampionPoints([GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] userType, integer championPoints)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | [GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] | The user type for the group listing. |
| championPoints | integer | The champion points value to set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
local userType = GROUP_FINDER_USER_TYPE_LEADER
local championPoints = 5000
SetGroupFinderUserTypeGroupListingChampionPoints(userType, championPoints)
