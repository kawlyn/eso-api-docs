+++
title = "GetSkillBuildInfo"
api_version = "101051"
category = "General"
+++

# GetSkillBuildInfo

Retrieves the name, description, and role information for a specific skill build.

## Signature

```lua
GetSkillBuildInfo(*integer* _skillBuildId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillBuildId | integer | The unique identifier of the skill build. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| name | string | The name of the skill build. |
| description | string | The description of the skill build. |
| isTank | bool | True if the build is configured for tanking. |
| isHealer | bool | True if the build is configured for healing. |
| isDPS | bool | True if the build is configured for damage dealing. |

## Example

```lua
local name, description, isTank, isHealer, isDPS = GetSkillBuildInfo(skillBuildId)
