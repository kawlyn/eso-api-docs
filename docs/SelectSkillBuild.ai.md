+++
title = "SelectSkillBuild"
api_version = "101051"
category = "General"
+++

# SelectSkillBuild

Selects a specific skill build or advanced mode based on the provided ID and mode flag.

## Signature

```lua
SelectSkillBuild(*integer* _skillBuildId_, *bool* _isAdvancedMode_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillBuildId | integer | The ID of the skill build to select. |
| isAdvancedMode | bool | A boolean value indicating whether to select advanced mode. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| None | None | None |

## Example

```lua
SelectSkillBuild(0, true)
-- or
SelectSkillBuild(self.skillBuilds[1].id, false)
