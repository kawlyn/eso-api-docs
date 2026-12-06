+++
title = "DoesActivitySetHaveAvailablityRequirementList"
api_version = "101051"
category = "General"
+++

# DoesActivitySetHaveAvailablityRequirementList

Checks if the specified activity set has an availability requirement list.

## Signature

```lua
integer activitySetId
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activitySetId | integer | The ID of the activity set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| hasAvailablityReq | bool | `true` if the activity set has an availability requirement list, otherwise `false`. |

## Example

```lua
self.hasAvailabilityRequirementList = DoesActivitySetHaveAvailablityRequirementList(activitySetId)
