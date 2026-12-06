+++
title = "TriggerTutorialWithPosition"
api_version = "101051"
category = "General"
+++

# TriggerTutorialWithPosition

Triggers a tutorial with a specific trigger type, anchor position, and screen offsets, returning a boolean indicating success.

## Signature

```lua
TriggerTutorialWithPosition(*[TutorialTrigger|#TutorialTrigger]* _tutorialTrigger_, *[AnchorPosition|#AnchorPosition]* _anchor_, *number* _offsetX_, *number* _offsetY_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tutorialTrigger | TutorialTrigger | The tutorial trigger to fire. |
| anchor | AnchorPosition | The anchor position for the tutorial. |
| offsetX | number | The horizontal offset. |
| offsetY | number | The vertical offset. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| success | bool | True if the tutorial was successfully triggered, otherwise false. |

## Example

```lua
local success = TriggerTutorialWithPosition(triggerType, anchorPosition, screenX, screenY)
