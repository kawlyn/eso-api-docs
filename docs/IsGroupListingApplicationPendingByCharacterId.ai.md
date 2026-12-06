+++
title = "IsGroupListingApplicationPendingByCharacterId"
api_version = "101051"
category = "Group & Instance"
+++

# IsGroupListingApplicationPendingByCharacterId

Checks whether a group listing application is pending for the specified character ID.

## Signature

```lua
IsGroupListingApplicationPendingByCharacterId(*id64* _applicantCharId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| applicantCharId | id64 | The character ID of the applicant. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| isPending | bool | True if the application is pending, false otherwise. |

## Example

```lua
local isPending = IsGroupListingApplicationPendingByCharacterId(characterId)
