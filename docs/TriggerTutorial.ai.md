+++
title = "TriggerTutorial"
api_version = "101051"
category = "General"
+++

# TriggerTutorial

Triggers a tutorial event based on the provided trigger type and returns a boolean indicating success.

## Signature

```lua
TriggerTutorial(*[TutorialTrigger|#TutorialTrigger]* _tutorialTrigger_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tutorialTrigger | [TutorialTrigger|#TutorialTrigger] | The specific tutorial trigger to fire. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| success | bool | True if the tutorial trigger fired successfully, otherwise false. |

## Example

```lua
TriggerTutorial(TUTORIAL_TRIGGER_ZONE_STORIES_SHOWN)
