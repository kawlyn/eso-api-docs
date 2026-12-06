+++
title = "DoesGroupFinderUserTypeGroupListingRequireChampion"
api_version = "101051"
category = "Group & Instance"
+++

# DoesGroupFinderUserTypeGroupListingRequireChampion

Checks whether a group listing for a specific user type requires champions.

## Signature

```lua
DoesGroupFinderUserTypeGroupListingRequireChampion([GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] userType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | [GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] | The user type to check for champion requirements. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| requiresChampion | bool | True if the group listing requires champions, false otherwise. |

## Example

```lua
local requiresChampion = DoesGroupFinderUserTypeGroupListingRequireChampion(GROUP_FINDER_USER_TYPE_LFG)
