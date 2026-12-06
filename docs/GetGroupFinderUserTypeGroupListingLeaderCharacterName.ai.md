+++
title = "GetGroupFinderUserTypeGroupListingLeaderCharacterName"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupFinderUserTypeGroupListingLeaderCharacterName

Returns the character name of the leader for a specific group listing user type.

## Signature

```lua
GetGroupFinderUserTypeGroupListingLeaderCharacterName([GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] userType)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| userType | [GroupFinderGroupListingUserType|#GroupFinderGroupListingUserType] | The user type of the group listing. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| characterName | string | The leader's character name. |

## Example

```lua
local leaderName = GetGroupFinderUserTypeGroupListingLeaderCharacterName(GroupFinderGroupListingUserType.Leader)
