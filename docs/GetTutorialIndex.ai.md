+++
title = "GetTutorialIndex"
api_version = "101051"
category = "General"
+++

# GetTutorialIndex

Returns the tutorial index associated with the provided tutorial trigger.

## Signature

```lua
GetTutorialIndex(*[TutorialTrigger|#TutorialTrigger]* _tutorialTrigger_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| tutorialTrigger | [TutorialTrigger|#TutorialTrigger] | The tutorial trigger object. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| tutorialIndex | luaindex | The tutorial index associated with the trigger. |

## Example

```lua
local tutorialIndex = pointerBox:GetTutorialIndex()
if tutorialIndex then
    -- Do something with the index
end
