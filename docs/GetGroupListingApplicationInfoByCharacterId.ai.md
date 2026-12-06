+++
title = "GetGroupListingApplicationInfoByCharacterId"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupListingApplicationInfoByCharacterId

Retrieves information about a character who has applied to a group listing.

## Signature

```lua
GetGroupListingApplicationInfoByCharacterId(*id64* _applicantCharId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| applicantCharId | id64 | The character ID of the applicant. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| displayName | string | The display name of the applicant. |
| characterName | string | The character name of the applicant. |
| classId | integer | The class ID of the applicant. |
| level | integer | The level of the applicant. |
| championPoints | integer | The champion points of the applicant. |
| role | [LFGRole|#LFGRole] | The role of the applicant. |

## Example

```lua
local displayName, characterName, classId, level, championPoints, role = GetGroupListingApplicationInfoByCharacterId(applicantCharacterId)
