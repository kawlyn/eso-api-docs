+++
title = "RemoveTutorial"
api_version = "101051"
category = "General"
+++

# RemoveTutorial

Removes a tutorial from the tutorial manager based on the specified tutorial trigger.

## Signature

```lua
RemoveTutorial(*[TutorialTrigger|#TutorialTrigger]* _tutorialTrigger_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tutorialTrigger | [TutorialTrigger|#TutorialTrigger] | The tutorial trigger to remove. This can be a `TUTORIAL_TRIGGER` enum or a table containing tutorial fields. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
function Tutorial_Manager:RemoveTutorialByTrigger(tutorialTrigger)
    RemoveTutorial(tutorialTrigger)
end
