+++
title = "GetNumSkillBuildAbilities"
api_version = "101051"
category = "General"
+++

# GetNumSkillBuildAbilities

Returns the number of abilities in the specified skill build.

## Signature

```lua
GetNumSkillBuildAbilities(*integer* _skillBuildId_)
```

## Parameters

| Name | Type | Description |
| :--- | :--- | :--- |
| skillBuildId | integer | The ID of the skill build to query. |

## Returns

| Name | Type | Description |
| :--- | :--- | :--- |
| numSkillBuilds | integer | The number of abilities in the specified skill build. |

## Example

```lua
local count = GetNumSkillBuildAbilities(1)
