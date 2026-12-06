+++
title = "ShouldActivityForceFullPanelKeyboard"
api_version = "101051"
category = "General"
+++

# ShouldActivityForceFullPanelKeyboard

Determines whether a specific activity requires the full panel keyboard layout.

## Signature

```lua
ShouldActivityForceFullPanelKeyboard(*integer* _activityId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activityId | integer | The unique identifier of the activity. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| forceFullPanelKeyboard | bool | True if the activity requires the full panel keyboard layout; otherwise, false. |

## Example

```lua
local forceFullPanelKeyboard = ShouldActivityForceFullPanelKeyboard(activityId)
