+++
title = "GetActivitySetInfo"
api_version = "101051"
category = "General"
+++

# GetActivitySetInfo

Retrieves the name, description, and sort order of an activity set.

## Signature

```lua
GetActivitySetInfo(*integer* _activitySetId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activitySetId | integer | The ID of the activity set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the activity set. |
| description | string | The description of the activity set. |
| sortOrder | integer | The sort order of the activity set. |

## Example

```lua
local rawName, description, sortOrder = GetActivitySetInfo(activitySetId)
