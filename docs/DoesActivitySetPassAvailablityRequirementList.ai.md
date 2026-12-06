+++
title = "DoesActivitySetPassAvailablityRequirementList"
api_version = "101051"
category = "General"
+++

# DoesActivitySetPassAvailablityRequirementList

Checks if an activity set passes the availability requirement list and returns a boolean indicating success along with an error string ID if the check fails.

## Signature

```lua
*DoesActivitySetPassAvailablityRequirementList(*integer* _activitySetId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activitySetId | integer | The ID of the activity set to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| passesAvailablityReq | bool | True if the activity set passes the requirement list, false otherwise. |
| errorStringId | integer | The error string ID if the activity set does not pass the requirement list. |

## Example

```lua
local isAvailable, errorStringId = DoesActivitySetPassAvailablityRequirementList(activitySetId)
