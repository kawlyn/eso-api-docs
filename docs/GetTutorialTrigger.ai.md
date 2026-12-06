+++
title = "GetTutorialTrigger"
api_version = "101051"
category = "General"
+++

# GetTutorialTrigger

Retrieves the tutorial trigger associated with a specific crafting type and mode.

## Signature

```lua
GetTutorialTrigger(*luaindex* _tutorialIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tutorialIndex | luaindex | Identifies the crafting type. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| tutorialTrigger | [TutorialTrigger|#TutorialTrigger]:nilable | The tutorial trigger associated with the crafting type and mode. |

## Example

```lua
TriggerTutorial(self.GetTutorialTrigger(self, GetCraftingInteractionType(), mode))
