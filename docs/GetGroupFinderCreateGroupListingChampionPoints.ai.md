+++
title = "GetGroupFinderCreateGroupListingChampionPoints"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupFinderCreateGroupListingChampionPoints

Returns the champion points for a specific user type when creating a group finder listing.

## Signature

```lua
GetGroupFinderCreateGroupListingChampionPoints([GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] userType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | GroupFinderGroupListingUserType | The type of user for the group finder listing. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| championPoints | integer | The champion points associated with the user type. |

## Example

```lua
local points = GetGroupFinderCreateGroupListingChampionPoints(GROUP_FINDER_USER_TYPE_LEADER)
