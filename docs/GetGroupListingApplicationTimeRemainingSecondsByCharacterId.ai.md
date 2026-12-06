+++
title = "GetGroupListingApplicationTimeRemainingSecondsByCharacterId"
api_version = "101051"
category = "Group & Instance"
+++

# GetGroupListingApplicationTimeRemainingSecondsByCharacterId

Returns the time remaining in seconds for a group listing application associated with the specified character ID.

## Signature

```lua
GetGroupListingApplicationTimeRemainingSecondsByCharacterId(id64 applicantCharId)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| applicantCharId | id64 | The character ID of the applicant. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| timeRemainingSeconds | integer | The remaining time in seconds. |

## Example

```lua
local timeRemaining = GetGroupListingApplicationTimeRemainingSecondsByCharacterId(1234567890)
