+++
title = "CanTutorialBeSeen"
api_version = "101051"
category = "General"
+++

# CanTutorialBeSeen

Checks if a tutorial with the specified ID can be displayed to the player.

## Signature

```lua
CanTutorialBeSeen(*integer* _tutorialId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tutorialId | integer | The ID of the tutorial to check. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| canBeSeen | bool | True if the tutorial can be seen, false otherwise. |

## Example

```lua
local canSeeAbilityScribedTutorial = CanTutorialBeSeen(TUTORIAL_TRIGGER_SCRIBING_ABILITY_SCRIBED)
if canSeeAbilityScribedTutorial then
    TriggerTutorial(TUTORIAL_TRIGGER_SCRIBING_ABILITY_SCRIBED)
end
