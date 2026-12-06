+++
title = "GetTutorialId"
api_version = "101051"
category = "General"
+++

# GetTutorialId

Returns the tutorial ID associated with the provided tutorial trigger and optional parameter.

## Signature

```lua
GetTutorialId(*[TutorialTrigger|#TutorialTrigger]* _tutorialTrigger_, *integer:nilable* _param_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tutorialTrigger | TutorialTrigger | The tutorial trigger to look up. |
| param | integer:nilable | An optional parameter associated with the trigger. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| tutorialId | integer | The tutorial ID corresponding to the trigger and parameter. |

## Example

```lua
local tutorialId = GetTutorialId(TUTORIAL_TRIGGER_CAMPAIGN_BROWSER_OPENED)
if CanTutorialBeSeen(tutorialId) then
    -- Logic to handle tutorial
end
