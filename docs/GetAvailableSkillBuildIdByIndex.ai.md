+++
title = "GetAvailableSkillBuildIdByIndex"
api_version = "101051"
category = "General"
+++

# GetAvailableSkillBuildIdByIndex

Retrieves the unique identifier for a skill build at a specific index within the list of available builds.

## Signature

```lua
GetAvailableSkillBuildIdByIndex(*luaindex* _skillBuildIndex_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillBuildIndex | luaindex | The index of the skill build in the list of available builds. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| skillBuildId | integer | The unique identifier for the skill build. |

## Example

```lua
local skillBuildId = GetAvailableSkillBuildIdByIndex(skillBuildIndex)
