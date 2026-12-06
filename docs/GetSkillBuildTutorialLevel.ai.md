+++
title = "GetSkillBuildTutorialLevel"
api_version = "101051"
category = "General"
+++

# GetSkillBuildTutorialLevel

Returns the level threshold required to trigger the skill build tutorial.

## Signature

```lua
GetSkillBuildTutorialLevel()
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| level | integer | The level threshold required to trigger the skill build tutorial. |

## Example

```lua
local level = GetUnitLevel("player")
if level >= GetSkillBuildTutorialLevel() then
    TriggerTutorial(TUTORIAL_TRIGGER_SKILL_BUILD_SELECTION_POINTER_BOX)
end
