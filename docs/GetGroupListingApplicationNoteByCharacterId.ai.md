+++
title = "GetGroupListingApplicationNoteByCharacterId"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupListingApplicationNoteByCharacterId

Retrieves the application note associated with a specific character ID in the group finder.

## Signature

```lua
GetGroupListingApplicationNoteByCharacterId(*id64* _applicantCharId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| applicantCharId | id64 | The character ID of the applicant. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| note | string | The application note string. |

## Example

```lua
local note = GetGroupListingApplicationNoteByCharacterId(characterId)
