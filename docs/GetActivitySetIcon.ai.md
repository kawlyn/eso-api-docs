+++
title = "GetActivitySetIcon"
api_version = "101051"
category = "General"
+++

# GetActivitySetIcon

Retrieves the icon texture name for a specific activity set.

## Signature

```lua
GetActivitySetIcon(*integer* _activitySetId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activitySetId | integer | The ID of the activity set. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| icon | textureName | The icon texture name for the activity set. |

## Example

```lua
local icon = GetActivitySetIcon(activitySetId)
