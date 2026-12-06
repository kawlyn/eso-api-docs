+++
title = "GetNextGroupListingApplicationCharacterId"
api_version = "101051"
category = "Group & Instance"
+++

# GetNextGroupListingApplicationCharacterId

Returns the next applicant character ID in the group listing application sequence.

## Signature

```lua
GetNextGroupListingApplicationCharacterId(*id64:nilable* _lastApplicantCharId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| lastApplicantCharId | id64:nilable | The ID of the last applicant character to check for the next one. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| nextApplicantCharId | id64:nilable | The ID of the next applicant character in the sequence. |

## Example

```lua
return GetNextGroupListingApplicationCharacterId(lastApplicationCharacterId)
