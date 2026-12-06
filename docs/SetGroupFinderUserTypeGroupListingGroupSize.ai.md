+++
title = "SetGroupFinderUserTypeGroupListingGroupSize"
api_version = "101051"
category = "Group & Instance"
+++

# SetGroupFinderUserTypeGroupListingGroupSize

Sets the group size for a specific user type in the group finder listing.

## Signature

```lua
SetGroupFinderUserTypeGroupListingGroupSize(*[GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType]* _userType_, *[GroupFinderGroupSize|#GroupFinderGroupSize]* _groupSize_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | [GroupFinderGroupListingUserType](#GroupFinderGroupListingUserType) | The user type for the group listing. |
| groupSize | [GroupFinderGroupSize](#GroupFinderGroupSize) | The group size to set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SetGroupFinderUserTypeGroupListingGroupSize(userType, groupSize)
