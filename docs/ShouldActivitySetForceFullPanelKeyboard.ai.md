+++
title = "ShouldActivitySetForceFullPanelKeyboard"
api_version = "101051"
category = "General"
+++

# ShouldActivitySetForceFullPanelKeyboard

Checks an activity set ID and returns a boolean indicating whether the keyboard interface should be displayed as a full panel.

## Signature

```lua
ShouldActivitySetForceFullPanelKeyboard(*integer* _activitySetId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| activitySetId | integer | The ID of the activity set to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| forceFullPanelKeyboard | bool | True if the keyboard interface should be displayed as a full panel, otherwise false. |

## Example

```lua
local forceFullPanelKeyboard = ShouldActivitySetForceFullPanelKeyboard(activitySetId)
