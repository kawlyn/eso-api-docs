+++
title = "TriggerTutorialWithParam"
api_version = "101051"
category = "General"
+++

# TriggerTutorialWithParam

Triggers a tutorial with a specific parameter and returns a success status.

## Signature

```lua
TriggerTutorialWithParam(*[TutorialTrigger|#TutorialTrigger]* _tutorialTrigger_, *integer* _param_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tutorialTrigger | TutorialTrigger | The tutorial trigger to fire. |
| param | integer | The integer parameter to pass to the tutorial trigger. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| success | bool | True if the tutorial was triggered, false otherwise. |

## Example

```lua
local success = TriggerTutorialWithParam(TUTORIAL_TRIGGER_NAME, 1)
